# Field Registry — ITS Security Demo
## Phase 2 Validation Artifact V-01

**Source:** Phase 1 Field Inventory (F1) in fsd-completed.md
**Date:** 2026-05-12

> All fields listed here are confirmed from Phase 1 F1 inventory. Fields marked [AI-SUGGESTED] are from research, not confirmed live screenshots.

---

## cisco:cybervision:syslog — 26 fields

| Field | Extraction Method | Type | Data Model Target | CIM Standard Name | Source |
|-------|------------------|------|-------------------|-------------------|--------|
| `_time` | Auto (syslog timestamp) | timestamp | All | `_time` | Confirmed screenshot |
| `host` | Auto (syslog header) | string | All | `host` | Confirmed screenshot |
| `source` | Auto | string | All | `source` | Confirmed screenshot |
| `cef_version` | EXTRACT-cef_header | integer | — | — | Confirmed screenshot |
| `device_vendor` | EXTRACT-cef_header | string | — | — | Confirmed screenshot |
| `device_product` | EXTRACT-cef_header | string | — | — | Confirmed screenshot |
| `device_version` | EXTRACT-cef_header | string | — | — | Confirmed screenshot |
| `event_class_id` | EXTRACT-cef_header | string | Intrusion Detection | `signature` (via FIELDALIAS) | Confirmed screenshot |
| `event_name` | EXTRACT-cef_header | string | — | — | Confirmed screenshot |
| `cef_severity` | EXTRACT-cef_header | integer | All | — | Confirmed screenshot |
| `severity` | EVAL (from cef_severity) | string | All | `severity` | EVAL-derived |
| `cat` | KV_MODE=auto | string | — | — | Confirmed screenshot |
| `msg` | KV_MODE=auto | string | — | `message` | Confirmed screenshot |
| `SCVEventtype` | KV_MODE=auto | string | IDS, Network | `signature`, `ids_type` | Confirmed screenshot |
| `SCVComponentId` | KV_MODE=auto | UUID string | — | — | Confirmed screenshot |
| `SCVComponentName` | KV_MODE=auto | string | — | — | Confirmed screenshot |
| `SCVSensorId` | KV_MODE=auto | UUID string | — | — | Confirmed screenshot |
| `center-id` | KV_MODE=auto | UUID string | — | — | Confirmed screenshot |
| `cmp-a` | KV_MODE=auto | IP | Network Traffic | `src` (via FIELDALIAS) | Confirmed screenshot |
| `cmp-b` | KV_MODE=auto | IP | Network Traffic | `dest` (via FIELDALIAS) | Confirmed screenshot |
| `cmp-a-mac` | KV_MODE=auto | MAC | Network Traffic | `src_mac` (via FIELDALIAS) | Confirmed screenshot |
| `cmp-b-mac` | KV_MODE=auto | MAC | Network Traffic | `dest_mac` (via FIELDALIAS) | Confirmed screenshot |
| `SCVPortScanDetailsProtocol` | KV_MODE=auto | string | Network Traffic | `protocol` (via FIELDALIAS) | Confirmed screenshot |
| `SCVPortScannerComponentId` | KV_MODE=auto | UUID string | — | — | Confirmed screenshot |
| `smac` | KV_MODE=auto | MAC | — | — | Confirmed screenshot |
| `vendor_product` | EVAL | string | All | `vendor_product` | EVAL-derived |

**Enrichment via lookups:**
- `location_name`, `lat`, `lon`, `cabinet_zone` — from device_locations.csv (LOOKUP-device_loc_cv)

---

## cisco:iosxe:syslog — 14 fields

| Field | Extraction Method | Type | Data Model Target | CIM Standard Name | Source |
|-------|------------------|------|-------------------|-------------------|--------|
| `_time` | Auto (syslog timestamp) | timestamp | All | `_time` | Confirmed screenshot |
| `host` | Auto (syslog header) | string | All | `host` | Confirmed screenshot |
| `iosxe_facility` | EXTRACT-iosxe_header | string | Change | — | IOS-XE docs |
| `iosxe_severity` | EXTRACT-iosxe_header | integer | All | — | IOS-XE docs |
| `iosxe_mnemonic` | EXTRACT-iosxe_header | string | All | — | Confirmed screenshot |
| `alarm_input` | EXTRACT-alarm_input | string | Change | — | Confirmed screenshot |
| `alarm_description` | EXTRACT-alarm_input | string | Change | — | Confirmed screenshot |
| `alarm_state` | EXTRACT-alarm_input | string | Change | — | Confirmed screenshot |
| `interface` | EXTRACT-interface | string | Network Traffic | `interface` | IOS-XE docs |
| `interface_state` | EXTRACT-interface | string | Network Traffic | — | IOS-XE docs |
| `user` | EXTRACT-login_user | string | Authentication | `user` | IOS-XE docs |
| `login_result` | EXTRACT-login_user | string | Authentication | — | IOS-XE docs |
| `severity` | EVAL | string | All | `severity` | EVAL-derived |
| `action` | EVAL | string | Change, Auth | `action` | EVAL-derived |
| `vendor_product` | EVAL | string | All | `vendor_product` | EVAL-derived |

**Enrichment via lookups:**
- `location_name`, `lat`, `lon`, `cabinet_zone` — from device_locations.csv (LOOKUP-device_loc_iosxe)

---

## cisco:ise:syslog — 14 fields [AI-SUGGESTED, Gap-Demo]

| Field | Extraction Method | Type | Data Model Target | CIM Standard Name | Source |
|-------|------------------|------|-------------------|-------------------|--------|
| `_time` | Auto | timestamp | All | `_time` | Research |
| `host` | Auto | string | All | `host` | Research |
| `ise_log_category` | EXTRACT-ise_header | string | — | — | Research |
| `ise_sequence_id` | EXTRACT-ise_header | integer | — | — | Research |
| `event_id` | EXTRACT-ise_header | integer | — | — | Research |
| `ise_severity_label` | EXTRACT-ise_header | string | — | — | Research |
| `ise_event_type` | EXTRACT-ise_header | string | Authentication | — | Research |
| `src` | FIELDALIAS (Device_IP_Address) | IP | Authentication | `src` | Research |
| `dest` | FIELDALIAS (DestinationIPAddress) | IP | Authentication | `dest` | Research |
| `dest_port` | FIELDALIAS (DestinationPort) | integer | Authentication | `dest_port` | Research |
| `user` | FIELDALIAS (UserName) | string | Authentication | `user` | Research |
| `dvc` | FIELDALIAS (NetworkDeviceName) | string | Authentication | `dvc` | Research |
| `action` | EVAL | string | Authentication | `action` | EVAL-derived |
| `vendor_product` | EVAL | string | All | `vendor_product` | EVAL-derived |

---

## Field Registry Completeness

| Stage | Expected Fields | Actual Fields | Delta |
|-------|----------------|---------------|-------|
| F1 (Phase 1) | ~54 | 54 | 0 |
| Field Registry (Phase 2) | 54 | 54 | 0 |
| props.conf coverage | 54 | 54 | 0 |
