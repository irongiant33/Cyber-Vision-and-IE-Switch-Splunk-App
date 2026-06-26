# Data Dictionary — ITS Security Demo (cisco_its_demo)
## Version 1.0.0 | 2026-05-12

This document describes all data fields, sourcetypes, indexes, and configuration elements in the cisco_its_demo Splunk app.

---

## Indexes

| Index | Sourcetypes | Description | Estimated Daily Volume |
|-------|------------|-------------|----------------------|
| `cisco_its_security` | `cisco:cybervision:syslog`, `cisco:ise:syslog` | OT security events from Cyber Vision and ISE | 5–50 MB/day (depends on environment) |
| `cisco_its_network` | `cisco:iosxe:syslog` | Network and infrastructure events from IOS-XE devices | 1–10 MB/day |

---

## Sourcetype: cisco:cybervision:syslog

**Format:** CEF (Common Event Format) via UDP syslog
**Source:** Cisco Cyber Vision Center (10.100.114.6)
**Transport:** UDP port 516

### Key Fields

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `_time` | timestamp | Event timestamp (UTC) | 2026-05-11T17:03:37 |
| `host` | string | Cyber Vision center IP | 10.100.114.6 |
| `source` | string | Transport source | udp:516 |
| `cef_version` | integer | CEF version | 0 |
| `device_vendor` | string | Always "Cisco" | Cisco |
| `device_product` | string | Always "Cyber Vision" | Cyber Vision |
| `device_version` | string | CV version | 1.0 |
| `event_class_id` | string | Event category ID | port_scan, component_new |
| `event_name` | string | Human-readable event name | Port scan detection |
| `cef_severity` | integer (1-10) | CEF severity level | 3, 7, 9 |
| `severity` | string | Normalized severity | critical, high, medium, low |
| `cat` | string | Event category | Security Events, Inventory Events |
| `msg` | string | Human-readable description | Port scan detected by 192.168.205.4 on 192.168.205.3 |
| `SCVEventtype` | string | Cyber Vision event type | port_scan, new_component |
| `SCVComponentId` | UUID | CV component identifier | 594b11ab-34b0-... |
| `SCVComponentName` | string | Device display name in CV | Econolite Cobalt |
| `SCVSensorId` | UUID | CV sensor that detected event | b738f1a5-7b60-... |
| `center-id` | UUID | CV center identifier | 442cd5dc-2d8d-... |
| `cmp-a` | IP | Source IP (for network events) | 192.168.205.4 |
| `cmp-b` | IP | Destination IP (for network events) | 192.168.205.3 |
| `cmp-a-mac` | MAC | Source MAC address | dc:a6:32:c0:82:af |
| `cmp-b-mac` | MAC | Destination MAC address | 00:04:81:00:aa:8a |
| `SCVPortScanDetailsProtocol` | string | Port scan protocol | TCP, UDP |
| `SCVPortScannerComponentId` | UUID | CV ID of the scanning device | d1d94132-f775-... |
| `smac` | MAC | Source MAC (new component events) | 00:14:22:01:13:00 |
| `src` | IP | CIM-normalized source IP (aliased from cmp-a) | 192.168.205.4 |
| `dest` | IP | CIM-normalized dest IP (aliased from cmp-b) | 192.168.205.3 |
| `src_mac` | MAC | CIM-normalized source MAC | dc:a6:32:c0:82:af |
| `dest_mac` | MAC | CIM-normalized dest MAC | 00:04:81:00:aa:8a |
| `signature` | string | CIM IDS signature (aliased from SCVEventtype) | port_scan |
| `vendor_product` | string | CIM vendor_product | Cisco Cyber Vision |
| `location_name` | string | Location from device_locations lookup | Roadways Cabinet Alpha |
| `lat` | float | Latitude from lookup | 38.9072 |
| `lon` | float | Longitude from lookup | -77.0369 |
| `cabinet_zone` | string | Cabinet zone from lookup | Field Cabinet |

---

## Sourcetype: cisco:iosxe:syslog

**Format:** IOS-XE syslog (BSD syslog format)
**Source:** Cisco IE3400 (192.168.205.2), IR1101
**Transport:** UDP syslog

### Key Fields

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `_time` | timestamp | Event timestamp | 2026-05-11T14:25:03 |
| `host` | string | Device IP | 192.168.205.2 |
| `iosxe_facility` | string | IOS-XE facility code | ENV, LINK, SYS, SEC_LOGIN |
| `iosxe_severity` | integer (0-7) | IOS-XE severity code | 3 (Error) |
| `iosxe_mnemonic` | string | Event mnemonic | ALARM_INPUT_TRIGGERED |
| `alarm_input` | string | Alarm input number | 1/1 |
| `alarm_description` | string | Alarm description | Cabinet Door |
| `alarm_state` | string | triggered or cleared | triggered |
| `interface` | string | Interface name | GigabitEthernet1/1 |
| `interface_state` | string | Interface state | up, down |
| `user` | string | Username for auth events | admin |
| `login_result` | string | Login Success or Failed | Failed |
| `severity` | string | Normalized severity | high, medium, low |
| `action` | string | CIM action | alarm_triggered, interface_change |
| `vendor_product` | string | CIM vendor_product | Cisco IOS-XE |
| `location_name` | string | Location from lookup | Roadways Cabinet Alpha |

---

## Sourcetype: cisco:ise:syslog [AI-SUGGESTED, Gap-Demo]

**Format:** Cisco ISE structured syslog
**Source:** Cisco ISE server
**Status:** Gap-Demo — not currently deployed in ITS America demo lab

### Key Fields

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `_time` | timestamp | Event timestamp | 2026-05-11T10:00:00 |
| `host` | string | ISE server IP | 192.168.200.10 |
| `ise_log_category` | string | ISE log category | CISE_Failed_Attempts |
| `ise_sequence_id` | integer | Log sequence | 0000000001 |
| `event_id` | integer | ISE event ID | 5400 |
| `ise_severity_label` | string | NOTICE, WARNING, ERROR | NOTICE |
| `ise_event_type` | string | Authentication event type | Failed-Authentication |
| `src` | IP | Device IP requesting auth | 192.168.205.4 |
| `dest` | IP | ISE server IP | 192.168.200.10 |
| `dest_port` | integer | Auth port | 1812 |
| `user` | string | Username | unknown |
| `protocol` | string | Auth protocol | Radius |
| `auth_method` | string | Auth method | MSCHAPV2 |
| `auth_protocol` | string | EAP protocol | EAP-PEAP |
| `dvc` | string | Network device name | IE3400_3AMV |
| `failure_reason` | string | Failure reason text | User authentication against Active Directory failed |
| `action` | string | CIM action | failure, success, allowed, blocked |
| `vendor_product` | string | CIM vendor_product | Cisco ISE |

---

## Macros

| Macro | Definition | Description |
|-------|-----------|-------------|
| `its_risk_window` | `900` | Risk correlation window in seconds (default 15m, tunable) |
| `its_cv_index` | `index=cisco_its_security sourcetype="cisco:cybervision:syslog"` | Cyber Vision base search |
| `its_network_index` | `index=cisco_its_network sourcetype="cisco:iosxe:syslog"` | IOS-XE base search |
| `its_ise_index` | `index=cisco_its_security sourcetype="cisco:ise:syslog"` | ISE base search [Gap-Demo] |
| `its_risk_score(1)` | `if($time_delta$<60,100,if($time_delta$<300,80,if($time_delta$<900,60,40)))` | Risk score from time delta |
| `its_cv_security_events` | CV index + security event filter | High-interest CV events |
| `its_door_alarms` | IOS-XE index + ALARM_INPUT_TRIGGERED filter | Cabinet door alarm events |

---

## Lookups

### device_locations.csv
Maps device IP addresses to geographic coordinates and zone metadata.

| Field | Description |
|-------|-------------|
| `device_ip` | Device IP address (match key) |
| `device_name` | Human-readable device name |
| `vendor` | Device vendor |
| `model` | Device model |
| `location_name` | Cabinet/location name |
| `lat` | Latitude (decimal degrees) |
| `lon` | Longitude (decimal degrees) |
| `cabinet_zone` | Cabinet zone classification |
| `role` | Device role |

### risk_weights.csv
Maps event types to base risk scores for risk calculation.

| Field | Description |
|-------|-------------|
| `event_type` | CV event type or IOS-XE mnemonic (match key) |
| `risk_base_score` | Base risk score (0-100) |
| `risk_category` | Critical/High/Medium/Low |
| `description` | Human-readable risk description |
| `cim_data_model` | CIM data model the event maps to |
| `action_required` | Recommended response action |
