"""
Cisco ISE syslog generator (Gap-Demo source).
Produces ISE-formatted syslog events matching cisco:ise:syslog sourcetype.

This generator produces test data for the Gap-Demo source (no live ISE in lab).
Fields derived from: outputs/3-validation/expected-data-formats.md
"""

import random
from datetime import datetime, timezone


SOURCETYPE = "cisco:ise:syslog"
# Splunk HEC payload target: {"index": "cisco_its_security"}
INDEX = "cisco_its_security"

USERS = ["jsmith", "aclark", "operator1", "techsupport", "admin"]
ENDPOINTS = [
    "192.168.205.10",
    "192.168.205.11",
    "192.168.205.12",
    "192.168.205.20",
]
POLICIES = [
    "Default Network Access",
    "OT_Device_Access",
    "Employee_WiFi",
    "Contractor_Access",
]
AUTH_PROTOCOLS = ["EAP-TLS", "PEAP-MSCHAPv2", "MAC_Auth"]

DEVICE_HOST = "10.100.100.50"  # Cisco ISE server IP — used as Splunk host field


def generate_auth_success(host=DEVICE_HOST):
    """Generate an authentication success event."""
    user = random.choice(USERS)
    endpoint = random.choice(ENDPOINTS)
    policy = random.choice(POLICIES)
    protocol = random.choice(AUTH_PROTOCOLS)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")

    event = (
        f"{ts} {host} CISE_Authentication 5200 0 0 "
        f"Authentication succeeded, username={user}, "
        f"endpoint-ip={endpoint}, AuthenticationPolicy={policy}, "
        f"AuthenticationProtocol={protocol}, IdentityGroup=Employee, "
        f"NetworkDeviceName=IE3400-Roadways, Result=Pass"
    )
    return event, SOURCETYPE, host


def generate_auth_failure(host=DEVICE_HOST):
    """Generate an authentication failure event."""
    user = random.choice(USERS)
    endpoint = random.choice(ENDPOINTS)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")

    event = (
        f"{ts} {host} CISE_Authentication 5400 0 0 "
        f"Authentication failed, username={user}, "
        f"endpoint-ip={endpoint}, FailureReason=24408 Invalid credentials, "
        f"NetworkDeviceName=IE3400-Roadways, Result=Fail"
    )
    return event, SOURCETYPE, host


def generate_authorization_event(host=DEVICE_HOST):
    """Generate an authorization (network access) event."""
    user = random.choice(USERS)
    endpoint = random.choice(ENDPOINTS)
    policy = random.choice(POLICIES)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")

    event = (
        f"{ts} {host} CISE_Authorization 5231 0 0 "
        f"Dynamic Authorization succeeded, username={user}, "
        f"endpoint-ip={endpoint}, AuthorizationPolicy={policy}, "
        f"NetworkDeviceName=IE3400-Roadways, Result=Pass"
    )
    return event, SOURCETYPE, host


def generate_events(scenario="normal_operations", count=10):
    """Generate a list of (event_text, sourcetype, device_host) tuples for the given scenario."""
    events = []

    if scenario == "normal_operations":
        for i in range(count):
            if i % 5 == 0:
                events.append(generate_auth_failure())
            elif i % 3 == 0:
                events.append(generate_authorization_event())
            else:
                events.append(generate_auth_success())

    elif scenario == "warning_escalation":
        for i in range(count):
            if i < count * 0.5:
                events.append(generate_auth_success())
            else:
                events.append(generate_auth_failure())

    elif scenario == "critical_event":
        # Multiple auth failures suggesting credential attack
        for i in range(count):
            if i < count * 0.8:
                events.append(generate_auth_failure())
            else:
                events.append(generate_auth_success())

    return events
