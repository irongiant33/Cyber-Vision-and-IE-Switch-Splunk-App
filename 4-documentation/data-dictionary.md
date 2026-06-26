# Data Dictionary — ITS America Security Demo
## cisco_its_demo v1.0.0

*Derived from outputs/3-validation/field-registry.md*

---

## Sourcetype: cisco:cybervision:syslog

**Description:** CEF-formatted syslog from Cisco Cyber Vision, capturing OT/IoT network events including port scans, new device discovery, and security alerts.

| Field | Type | Description | CIM Mapping | Example |
|---|---|---|---|---|
| `SCVEventtype` | string | Event category (port_scan, new_component, etc.) | signature | port_scan |
| `cmp-a` | string | Source component IP | src | 192.168.205.4 |
| `cmp-b` | string | Destination component IP | dest | 192.168.205.3 |
| `cmp-a-mac` | string | Source MAC address | src_mac | 00:50:56:ab:cd:ef |
| `cmp-b-mac` | string | Destination MAC address | dest_mac | 00:1a:2b:3c:4d:5e |
| `SCVPortScanDetailsProtocol` | string | Protocol used in port scan | protocol | TCP |
| `SCVComponentName` | string | New device display name | — | Dell Inc. |
| `SCVComponentId` | string | Internal component identifier | — | 42 |
| `cef_severity` | integer | CEF severity level (1-10) | — | 7 |
| `severity` | string | Normalized severity | — | high |
| `device_vendor` | string | Vendor (always Cisco) | vendor | Cisco |
| `device_product` | string | Product (always Cyber Vision) | product | Cyber Vision |
| `event_class_id` | string | CEF event class | — | port_scan |
| `event_name` | string | Human-readable event name | — | Port Scan Detected |
| `src` | string | CIM alias for cmp-a | src | 192.168.205.4 |
| `dest` | string | CIM alias for cmp-b | dest | 192.168.205.3 |
| `signature` | string | CIM alias for SCVEventtype | signature | port_scan |
| `vendor_product` | string | Combined vendor + product | vendor_product | Cisco Cyber Vision |

---

## Sourcetype: cisco:iosxe:syslog

**Description:** Standard IOS-XE syslog from Cisco IE3400 industrial switches, capturing operational events including door/cabinet alarms, interface changes, and system configuration.

| Field | Type | Description | CIM Mapping | Example |
|---|---|---|---|---|
| `iosxe_facility` | string | Syslog facility code | — | ENV |
| `iosxe_severity` | integer | Syslog severity (0-7) | — | 3 |
| `iosxe_mnemonic` | string | Event mnemonic | — | ALARM_INPUT_TRIGGERED |
| `alarm_input` | string | Alarm input number (for ENV events) | — | 1/1 |
| `alarm_description` | string | Human-readable alarm label | — | Cabinet Door |
| `alarm_state` | string | Alarm state (triggered/cleared) | action | triggered |
| `interface_name` | string | Interface for UPDOWN events | — | GigabitEthernet1/1 |
| `interface_state` | string | Interface up/down | — | down |
| `config_user` | string | User who made config change | user | admin |
| `login_user` | string | User who logged in | user | admin |
| `login_result` | string | Login success/failure | — | SUCCESS |
| `vendor_product` | string | Cisco IOS XE | vendor_product | Cisco IOS XE |

---

## Sourcetype: cisco:ise:syslog [Gap-Demo]

**Description:** Syslog from Cisco Identity Services Engine, capturing authentication and authorization events for network access control.

| Field | Type | Description | CIM Mapping | Example |
|---|---|---|---|---|
| `ise_message_code` | string | ISE message code | — | 5200 |
| `ise_message_text` | string | Full message description | — | Authentication succeeded |
| `ise_user` | string | Username attempting auth | user | jsmith |
| `ise_device_ip` | string | Authenticating device IP | src | 192.168.205.10 |
| `ise_policy` | string | Applied auth policy | — | Default Network Access |
| `ise_identity_group` | string | User identity group | — | Employee |
| `ise_auth_protocol` | string | Authentication protocol | — | EAP-TLS |
| `ise_result` | string | Authentication result | — | Pass |
| `action` | string | CIM normalized action | action | success |
| `vendor_product` | string | Cisco ISE | vendor_product | Cisco ISE |

---

## Lookups

### device_locations.csv
| Field | Description |
|---|---|
| device_ip | Device IP address (lookup key) |
| device_name | Friendly device name |
| vendor | Device vendor |
| model | Device model |
| location_name | Physical location description |
| lat | Latitude (decimal degrees) |
| lon | Longitude (decimal degrees) |
| cabinet_zone | Cabinet zone identifier |
| role | Device functional role |
| notes | Additional notes |

### risk_weights.csv
| Field | Description |
|---|---|
| event_type | Event type key (lookup key) |
| risk_base_score | Base risk score (0-100) |
| risk_category | Risk category label |
| description | Event description |
| cim_data_model | Associated CIM data model |
| recommended_action | Suggested response action |
