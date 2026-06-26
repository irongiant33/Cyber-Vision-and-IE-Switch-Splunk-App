"""
Cisco Cyber Vision syslog generator.
Produces CEF-formatted syslog events matching cisco:cybervision:syslog sourcetype.

Fields derived from: outputs/3-validation/expected-data-formats.md
"""

import random
import time
from datetime import datetime, timezone


SOURCETYPE = "cisco:cybervision:syslog"
# Splunk HEC payload target: {"index": "cisco_its_security"}
INDEX = "cisco_its_security"

OT_DEVICES = [
    ("192.168.205.3", "00:1a:2b:3c:4d:01", "Allen-Bradley PLC"),
    ("192.168.205.4", "00:1a:2b:3c:4d:02", "Siemens HMI"),
    ("192.168.205.5", "00:1a:2b:3c:4d:03", "Wonderware Server"),
    ("192.168.197.21", "00:50:56:12:34:56", "Dell Inc."),
]

KNOWN_PROTOCOLS = ["TCP", "UDP", "Modbus", "EtherNet/IP"]


DEVICE_HOST = "10.100.114.6"  # Cyber Vision sensor IP — used as Splunk host field


def generate_port_scan(host=DEVICE_HOST):
    """Generate a port scan detection event."""
    scanner = random.choice(OT_DEVICES)
    target = random.choice([d for d in OT_DEVICES if d[0] != scanner[0]])
    protocol = random.choice(KNOWN_PROTOCOLS)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")

    event = (
        f"{ts} {host} CEF:0|Cisco|Cyber Vision|4.3.0|port_scan|Port Scan|7|"
        f"SCVEventtype=port_scan cmp-a={scanner[0]} cmp-b={target[0]} "
        f"cmp-a-mac={scanner[1]} cmp-b-mac={target[1]} "
        f"SCVPortScanDetailsProtocol={protocol} "
        f"cat=Security Events msg=Port scan detected from {scanner[0]} to {target[0]}"
    )
    return event, SOURCETYPE, host


def generate_new_component(host=DEVICE_HOST):
    """Generate a new component discovery event."""
    device = random.choice(OT_DEVICES)
    component_id = random.randint(40, 99)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")

    event = (
        f"{ts} {host} CEF:0|Cisco|Cyber Vision|4.3.0|new_component|New Component Discovered|5|"
        f"SCVEventtype=new_component SCVComponentName={device[2].replace(' ', '_')} "
        f"SCVComponentId={component_id} cmp-a={device[0]} "
        f"cmp-a-mac={device[1]} cat=Inventory "
        f"msg=New component discovered: {device[2]} at {device[0]}"
    )
    return event, SOURCETYPE, host


def generate_security_event(host=DEVICE_HOST):
    """Generate a generic security event (non-scan)."""
    src_device = random.choice(OT_DEVICES)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")
    protocol = random.choice(KNOWN_PROTOCOLS)

    event = (
        f"{ts} {host} CEF:0|Cisco|Cyber Vision|4.3.0|security_event|OT Security Event|6|"
        f"SCVEventtype=security_event cmp-a={src_device[0]} "
        f"cmp-a-mac={src_device[1]} SCVPortScanDetailsProtocol={protocol} "
        f"cat=Security Events severity=6 "
        f"msg=Unusual protocol activity detected from {src_device[0]}"
    )
    return event, SOURCETYPE, host


def generate_normal_traffic(host=DEVICE_HOST):
    """Generate normal OT network communication event."""
    src = random.choice(OT_DEVICES)
    dst = random.choice([d for d in OT_DEVICES if d[0] != src[0]])
    protocol = random.choice(["Modbus", "EtherNet/IP"])
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")

    event = (
        f"{ts} {host} CEF:0|Cisco|Cyber Vision|4.3.0|traffic|OT Traffic|3|"
        f"SCVEventtype=traffic cmp-a={src[0]} cmp-b={dst[0]} "
        f"cmp-a-mac={src[1]} cmp-b-mac={dst[1]} "
        f"SCVPortScanDetailsProtocol={protocol} "
        f"cat=Network msg=Normal {protocol} communication"
    )
    return event, SOURCETYPE, host


def generate_events(scenario="normal_operations", count=10):
    """Generate a list of (event_text, sourcetype, device_host) tuples for the given scenario."""
    events = []

    if scenario == "normal_operations":
        for _ in range(count):
            events.append(generate_normal_traffic())

    elif scenario == "warning_escalation":
        for i in range(count):
            if i < count * 0.7:
                events.append(generate_normal_traffic())
            elif i < count * 0.9:
                events.append(generate_new_component())
            else:
                events.append(generate_port_scan())

    elif scenario == "critical_event":
        # Door open + port scan correlation scenario
        for i in range(count):
            if i == 0:
                # First event is a port scan — correlates with door open from IOS-XE
                events.append(generate_port_scan())
            elif i < 3:
                events.append(generate_new_component())
            else:
                events.append(generate_security_event())

    return events
