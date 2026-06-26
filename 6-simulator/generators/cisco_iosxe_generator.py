"""
Cisco IOS-XE syslog generator.
Produces IOS-XE formatted syslog events matching cisco:iosxe:syslog sourcetype.

Fields derived from: outputs/3-validation/expected-data-formats.md
"""

import random
from datetime import datetime, timezone


SOURCETYPE = "cisco:iosxe:syslog"
# Splunk HEC payload target: {"index": "cisco_its_network"}
INDEX = "cisco_its_network"

DEVICE_HOST = "192.168.205.2"  # IE3400 management IP — used as Splunk host field

INTERFACES = [
    "GigabitEthernet1/1",
    "GigabitEthernet1/2",
    "GigabitEthernet1/3",
    "Vlan1",
    "Te1/1",
]

USERS = ["admin", "readonly", "operator"]


def generate_door_alarm_triggered(host=DEVICE_HOST, alarm_id="1/1"):
    """Generate a cabinet door open alarm event."""
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")
    event = (
        f"{ts} {host}: *{ts}: %ENV-3-ALARM_INPUT_TRIGGERED: "
        f"Alarm input {alarm_id} (Cabinet Door): input alarm triggered"
    )
    return event, SOURCETYPE, host


def generate_door_alarm_cleared(host=DEVICE_HOST, alarm_id="1/1"):
    """Generate a cabinet door close/cleared alarm event."""
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")
    event = (
        f"{ts} {host}: *{ts}: %ENV-3-ALARM_INPUT_CLEARED: "
        f"Alarm input {alarm_id} (Cabinet Door): input alarm cleared"
    )
    return event, SOURCETYPE, host


def generate_interface_updown(host=DEVICE_HOST, state="down"):
    """Generate an interface state change event."""
    iface = random.choice(INTERFACES)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")
    event = (
        f"{ts} {host}: *{ts}: %LINK-3-UPDOWN: "
        f"Interface {iface}, changed state to {state}"
    )
    return event, SOURCETYPE, host


def generate_config_change(host=DEVICE_HOST):
    """Generate a configuration change event."""
    user = random.choice(USERS)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")
    event = (
        f"{ts} {host}: *{ts}: %SYS-5-CONFIG_I: "
        f"Configured from console by {user} on vty0 (192.168.1.100)"
    )
    return event, SOURCETYPE, host


def generate_login(host=DEVICE_HOST, success=True):
    """Generate a login event."""
    user = random.choice(USERS)
    ts = datetime.now(timezone.utc).strftime("%b %d %H:%M:%S")
    event = (
        f"{ts} {host}: *{ts}: %SEC_LOGIN-5-LOGIN_{'SUCCESS' if success else 'FAILED'}: "
        f"Login {'succeeded' if success else 'failed'} [user: {user}] "
        f"[Source: 192.168.1.100] [localport: 22]"
    )
    return event, SOURCETYPE, host


def generate_normal_event(host=DEVICE_HOST):
    """Generate a random normal operational event."""
    choice = random.randint(0, 3)
    if choice == 0:
        return generate_interface_updown(host, "up")
    elif choice == 1:
        return generate_config_change(host)
    elif choice == 2:
        return generate_login(host, True)
    else:
        return generate_interface_updown(host, "down")


def generate_events(scenario="normal_operations", count=10):
    """Generate a list of (event_text, sourcetype, device_host) tuples for the given scenario."""
    events = []
    host = DEVICE_HOST

    if scenario == "normal_operations":
        for i in range(count):
            # Inject a door-open alarm every ~8 events so normal_operations
            # produces correlatable data without requiring a separate scenario run.
            if i > 0 and i % 8 == 0:
                events.append(generate_door_alarm_triggered(host))
            else:
                events.append(generate_normal_event(host))

    elif scenario == "warning_escalation":
        for i in range(count):
            if i < count * 0.8:
                events.append(generate_normal_event(host))
            else:
                events.append(generate_door_alarm_triggered(host))

    elif scenario == "critical_event":
        # Start with door open — correlates with CV port scan
        events.append(generate_door_alarm_triggered(host))
        for i in range(1, count):
            if i < 3:
                events.append(generate_config_change(host))
            elif i == count - 1:
                events.append(generate_door_alarm_cleared(host))
            else:
                events.append(generate_normal_event(host))

    return events
