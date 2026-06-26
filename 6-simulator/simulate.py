#!/usr/bin/env python3
"""
ITS America Security Demo — Data Simulator
Sends realistic events to Splunk via HEC for all K1 sourcetypes.

Usage:
    python3 simulate.py --scenario normal_operations
    python3 simulate.py --scenario critical_event --count 20 --interval 2
    python3 simulate.py --scenario warning_escalation --dry-run

Requirements:
    pip install -r requirements.txt

Home lab / self-signed cert tip:
    Set verify_ssl: false in config.yaml and use https:// in hec_url.
    Splunk's HEC listener always speaks TLS on port 8088 — http:// will
    be rejected with "Connection reset by peer".
"""

import argparse
import json
import sys
import time
import uuid
import warnings
import yaml
import requests
import urllib3
from datetime import datetime, timezone
from pathlib import Path

# Add generators directory to path
sys.path.insert(0, str(Path(__file__).parent / "generators"))

import cisco_cybervision_generator as cv_gen
import cisco_iosxe_generator as iosxe_gen
import cisco_ise_generator as ise_gen


def load_config(config_path="config.yaml"):
    """Load simulator configuration."""
    with open(config_path) as f:
        return yaml.safe_load(f)


def send_to_hec(event_text, sourcetype, index, config, dry_run=False, device_host=None):
    """Send a single event to Splunk HEC.

    device_host: the originating device IP (e.g. '10.100.114.6').  When set,
    Splunk stores it as the event's host field so lookup joins on device_ip
    work correctly.  When None, Splunk uses the HEC listener's IP — which
    breaks device_locations lookup joins.
    """
    payload = {
        "time": int(datetime.now(timezone.utc).timestamp()),
        "sourcetype": sourcetype,
        "index": index,
        "event": event_text,
    }
    if device_host:
        payload["host"] = device_host

    if dry_run:
        host_tag = f" host={device_host}" if device_host else ""
        print(f"[DRY RUN] {sourcetype} → {index}{host_tag}: {event_text[:80]}...")
        return True

    url = f"{config['splunk']['hec_url']}/services/collector/event"
    verify = config["splunk"].get("verify_ssl", True)
    headers = {
        "Authorization": f"Splunk {config['splunk']['hec_token']}",
        "Content-Type": "application/json",
        # Required by Splunk Cloud HEC (code 10 "Data channel is missing" without this).
        # Splunk Enterprise accepts but ignores this header.
        "X-Splunk-Request-Channel": str(uuid.uuid4()),
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            data=json.dumps(payload),
            verify=verify,
            timeout=10,
        )
        if response.status_code == 200:
            return True
        else:
            print(
                f"ERROR: HEC returned {response.status_code}: {response.text}",
                file=sys.stderr,
            )
            return False
    except requests.exceptions.SSLError as e:
        # Raised directly when requests catches SSL failure before retry exhaustion.
        print(f"ERROR: SSL certificate error: {e}", file=sys.stderr)
        print(
            "  FIX: Set verify_ssl: false in config.yaml to skip certificate\n"
            "  validation for Splunk Enterprise instances with self-signed certs.",
            file=sys.stderr,
        )
        return False
    except requests.exceptions.ConnectionError as e:
        err_str = str(e)
        hec_url = config["splunk"]["hec_url"]
        # SSLError is often wrapped inside ConnectionError after urllib3 retries.
        if "CERTIFICATE_VERIFY_FAILED" in err_str or "SSLError" in err_str:
            print(f"ERROR: SSL certificate verification failed for {hec_url}", file=sys.stderr)
            print(
                "  FIX: Set verify_ssl: false in config.yaml to skip certificate\n"
                "  validation for Splunk Enterprise instances with self-signed certs.\n"
                "\n"
                "  In config.yaml:\n"
                "    verify_ssl: false",
                file=sys.stderr,
            )
        elif "Connection reset by peer" in err_str and hec_url.startswith("http://"):
            print(f"ERROR: Cannot connect to HEC: {err_str}", file=sys.stderr)
            print(
                "  FIX: Splunk HEC always uses TLS on port 8088 — even in home lab.\n"
                "  Change hec_url in config.yaml from http:// to https:// and set\n"
                "  verify_ssl: false to accept the self-signed certificate.",
                file=sys.stderr,
            )
        else:
            print(f"ERROR: Cannot connect to HEC: {err_str}", file=sys.stderr)
        return False


def run_scenario(scenario_name, count, interval, config, dry_run=False):
    """Run a named simulation scenario."""
    print(f"Running scenario: {scenario_name} ({count} events, {interval}s interval)")

    indexes = config["indexes"]

    # Generate events from all 3 generators
    cv_events = cv_gen.generate_events(scenario=scenario_name, count=count)
    iosxe_events = iosxe_gen.generate_events(scenario=scenario_name, count=count)
    ise_events = ise_gen.generate_events(scenario=scenario_name, count=count)

    # Interleave events from all sources
    # Each generator now returns (event_text, sourcetype, device_host) 3-tuples
    all_events = []
    for i in range(count):
        if i < len(cv_events):
            event_text, sourcetype, device_host = cv_events[i]
            all_events.append((event_text, sourcetype, indexes["security"], device_host))
        if i < len(iosxe_events):
            event_text, sourcetype, device_host = iosxe_events[i]
            all_events.append((event_text, sourcetype, indexes["network"], device_host))
        if i < len(ise_events):
            event_text, sourcetype, device_host = ise_events[i]
            all_events.append((event_text, sourcetype, indexes["security"], device_host))

    sent = 0
    failed = 0
    for event_text, sourcetype, index, device_host in all_events:
        success = send_to_hec(
            event_text, sourcetype, index, config,
            dry_run=dry_run, device_host=device_host
        )
        if success:
            sent += 1
            if not dry_run:
                print(f"  ✓ {sourcetype} → {index}")
        else:
            failed += 1
            # Stop spamming if first few all fail
            if failed >= 3 and sent == 0:
                remaining = len(all_events) - sent - failed
                print(
                    f"\nStopping early — first {failed} events all failed. "
                    f"({remaining} events not sent)",
                    file=sys.stderr,
                )
                break

        if interval > 0 and not dry_run:
            time.sleep(interval)

    print(f"\nCompleted: {sent} sent, {failed} failed")
    return failed == 0


def main():
    parser = argparse.ArgumentParser(
        description="ITS America Security Demo Simulator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "examples:\n"
            "  python3 simulate.py --scenario critical_event --dry-run\n"
            "  python3 simulate.py --scenario critical_event --count 10 --interval 2\n"
            "  python3 simulate.py --scenario normal_operations --count 50 --interval 5\n"
            "\nhome lab (self-signed cert):\n"
            "  In config.yaml set  hec_url: https://<ip>:8088  and  verify_ssl: false\n"
            "  Splunk HEC always uses TLS — http:// will be rejected."
        ),
    )
    parser.add_argument(
        "--scenario",
        choices=["normal_operations", "warning_escalation", "critical_event"],
        default="normal_operations",
        help="Scenario to simulate (default: normal_operations)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="Number of events per generator (default: 10)",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=1.0,
        help="Seconds between events (default: 1.0)",
    )
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Path to config.yaml (default: config.yaml)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print events without sending to Splunk",
    )

    args = parser.parse_args()
    config = load_config(args.config)

    # Suppress InsecureRequestWarning when verify_ssl=false
    if not config["splunk"].get("verify_ssl", True):
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    if not args.dry_run and "your-hec-token-here" in config["splunk"]["hec_token"]:
        print(
            "ERROR: Please update config.yaml with your actual HEC token before running.",
            file=sys.stderr,
        )
        print("Use --dry-run to test without sending events.", file=sys.stderr)
        sys.exit(1)

    # Warn if user left http:// in hec_url
    if not args.dry_run and config["splunk"]["hec_url"].startswith("http://"):
        print(
            "WARNING: hec_url uses http:// — Splunk HEC always speaks TLS on port 8088.\n"
            "If you see 'Connection reset by peer', change hec_url to https:// in config.yaml.",
            file=sys.stderr,
        )

    success = run_scenario(
        scenario_name=args.scenario,
        count=args.count,
        interval=args.interval,
        config=config,
        dry_run=args.dry_run,
    )

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
