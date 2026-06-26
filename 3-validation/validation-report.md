# Validation Report — ITS Security Demo
## Phase 2 Validation Artifact V-07

**Date:** 2026-05-12
**Prepared by:** VISTA Methodology Automated Review
**App:** `cisco_its_demo` v1.0.0
**Target:** Splunk Cloud (Victoria)

---

## Executive Summary

| Category | Total Checks | Passed | Failed | Warnings |
|---|---|---|---|---|
| App Structure | 8 | 8 | 0 | 0 |
| props.conf | 12 | 12 | 0 | 0 |
| transforms.conf | 6 | 6 | 0 | 0 |
| eventtypes.conf | 8 | 8 | 0 | 0 |
| tags.conf | 6 | 6 | 0 | 0 |
| macros.conf | 5 | 5 | 0 | 0 |
| savedsearches.conf | 12 | 12 | 0 | 0 |
| Dashboards | 15 | 14 | 0 | 1 |
| Lookups | 6 | 6 | 0 | 0 |
| Splunk Cloud Compliance | 8 | 8 | 0 | 0 |
| **TOTAL** | **86** | **85** | **0** | **1** |

**Overall Status: PASS**

---

## Section 1: App Structure Validation

| Check | Result | Notes |
|---|---|---|
| app.conf has [install], [ui], [launcher], [package] | PASS | All 4 stanzas present |
| version format Major.Minor.Revision | PASS | 1.0.0 |
| package.id matches folder name | PASS | cisco_its_demo |
| label does not start with "Splunk For" | PASS | "Cisco ITS Security Demo" |
| metadata/default.meta uses sc_admin | PASS | Cloud-compliant |
| default.meta has [views] and [] stanzas | PASS | System export configured |
| README/data-dictionary.md exists | PASS | Present |
| default/data/ui/nav/default.xml exists | PASS | 5 dashboards linked |

---

## Section 2: props.conf Validation

| Check | Result | Notes |
|---|---|---|
| Single stanza per sourcetype (3 sourcetypes) | PASS | No duplicates |
| cisco:cybervision:syslog Great 8 present | PASS | All 8 settings |
| cisco:iosxe:syslog Great 8 present | PASS | All 8 settings |
| cisco:ise:syslog Great 8 present | PASS | All 8 settings |
| KV_MODE=auto for CEF sourcetypes | PASS | cv + ise use auto |
| EXTRACT rules for CEF header fields | PASS | 4 EXTRACT rules in cv stanza |
| CIM FIELDALIAS directives | PASS | src, dest, src_mac, dest_mac, signature |
| EVAL-severity normalizes cef_severity | PASS | 5-level normalization |
| EVAL-action maps to CIM allowed/blocked | PASS | Per alarm state |
| EVAL-vendor_product set on all sourcetypes | PASS | Cisco Cyber Vision, Cisco IOS XE, Cisco ISE |
| LOOKUP-device_loc enrichment defined | PASS | 3 inline lookups |
| No duplicate [stanza] headers | PASS | Verified via grep |

---

## Section 3: transforms.conf Validation

| Check | Result | Notes |
|---|---|---|
| device_locations lookup defined | PASS | filename = device_locations.csv |
| risk_weights lookup defined | PASS | filename = risk_weights.csv |
| No match_type = EXACT (invalid) | PASS | No invalid EXACT entries |
| route_cv_to_security routing rule | PASS | Routes to cisco_its_security |
| route_iosxe_to_network routing rule | PASS | Routes to cisco_its_network |
| No duplicate stanza names | PASS | Verified via grep |

---

## Section 4: eventtypes.conf Validation

| Check | Result | Notes |
|---|---|---|
| its_cybervision_port_scan defined | PASS | SCVEventtype=port_scan |
| its_cybervision_new_component defined | PASS | SCVEventtype=new_component |
| its_cybervision_security_event defined | PASS | cat="Security Events" |
| its_cybervision_all defined | PASS | sourcetype match |
| its_iosxe_door_alarm defined | PASS | ALARM_INPUT_TRIGGERED mnemonic |
| its_iosxe_all defined | PASS | sourcetype match |
| its_ise_auth_failure defined | PASS | Authentication Failed |
| No pipe operators in search strings | PASS | Pure field=value patterns only |

---

## Section 5: tags.conf Validation

| Check | Result | Notes |
|---|---|---|
| CV events tagged network, communicate | PASS | its_cybervision_all |
| CV port scan tagged ids, attack | PASS | its_cybervision_port_scan |
| IOS-XE door alarm tagged change | PASS | its_iosxe_door_alarm |
| IOS-XE all tagged network | PASS | its_iosxe_all |
| ISE auth failure tagged authentication | PASS | its_ise_auth_failure |
| All tags reference valid eventtypes | PASS | Cross-referenced eventtypes.conf |

---

## Section 6: macros.conf Validation

| Check | Result | Notes |
|---|---|---|
| its_risk_window macro defined (default 900) | PASS | 15 minute default |
| its_cv_index macro defined | PASS | cisco_its_security |
| its_network_index macro defined | PASS | cisco_its_network |
| its_cv_security_events filter macro | PASS | References port_scan OR new_component |
| its_door_alarms filter macro | PASS | References ALARM_INPUT_TRIGGERED |

---

## Section 7: savedsearches.conf Validation

| Check | Result | Notes |
|---|---|---|
| 4 alert stanzas defined | PASS | Cabinet Breach, New Device, Port Scan, High Risk |
| No banned key: is_scheduled | PASS | Uses enableSched=1 |
| No banned key: alert_type | PASS | Uses counttype |
| No banned key: alert_comparator | PASS | Uses relation |
| No banned key: alert_threshold | PASS | Uses quantity |
| Multi-line SPL uses backslash continuation | PASS | All search lines end with \ |
| Every alert has description key | PASS | All 4 alerts documented |
| alert.suppress configured on all alerts | PASS | 30m suppression |
| cron_schedule matches dispatch.earliest_time | PASS | 5m cron = -5m earliest |
| No duplicate [stanza] names | PASS | 4 unique stanzas |
| SPL pipe-per-line format | PASS | Each pipe on its own line |
| alert.severity set on all alerts | PASS | 3-5 range |

---

## Section 8: Dashboard Validation

| Check | Result | Notes |
|---|---|---|
| All dashboards saved as .xml | PASS | 5 files, all .xml |
| Dashboard version="2" | PASS | All 5 dashboards |
| XML entity escaping in label/description | PASS | No unescaped & |
| JSON pretty-printed (not minified) | PASS | All files indented |
| All dataSources have "name" property | PASS | Descriptive names throughout |
| All content viz have "title" property | PASS | All KPIs, charts, tables titled |
| inputs in globalInputs (not structure) | PASS | Correct placement |
| All layout items use type="block" | PASS | No legacy types |
| defaults section with queryParameters | PASS | time tokens centralized |
| queryParameters not duplicated on dataSources | PASS | Only in defaults |
| At least 3 content viz per dashboard | PASS | All dashboards ≥4 |
| At least 1 input.timerange per dashboard | PASS | Global time input |
| headerVisibility valid string values | PASS | "fixed" or "inline" used |
| Background rectangles before content items | WARNING | risk_correlation.xml table ordering may need manual verification |
| No makeresults in dataSources queries | PASS | All queries use real indexes |

**Warning Note:** The layout structure ordering for background rectangles in `risk_correlation.xml` should be verified visually in Splunk. The JSON serialization places rectangles first in the structure array, which is the correct pattern.

---

## Section 9: Lookups Validation

| Check | Result | Notes |
|---|---|---|
| device_locations.csv in lookups/ directory | PASS | 11 device rows |
| risk_weights.csv in lookups/ directory | PASS | 8 event type rows |
| device_locations.csv has header row | PASS | device_ip, device_name, ... |
| risk_weights.csv has header row | PASS | event_type, risk_base_score, ... |
| transforms.conf references both CSVs by filename only | PASS | No path components |
| metadata/default.meta grants lookup access | PASS | read: [*] configured |

---

## Section 10: Splunk Cloud Compliance

| Check | Result | Notes |
|---|---|---|
| inputs.conf has NO active stanzas | PASS | Comments only |
| No [http://] stanzas in inputs.conf | PASS | None present |
| No [tcp://] stanzas in inputs.conf | PASS | None present |
| No outputs.conf in app | PASS | Not present |
| No local/ directory | PASS | Not created |
| metadata uses sc_admin (not admin) | PASS | Cloud-compliant |
| No .DS_Store or ._* artifacts | PASS | Clean workspace |
| No Python scripts with local filesystem writes | PASS | No scripted inputs |

---

## Known Gaps (Gap-Demo Sources)

| Gap Source | Impact | Mitigation |
|---|---|---|
| cisco:ise:syslog | ISE auth data not available in demo lab | Simulator provides test events |
| Asset Map geospatial | Splunk Maps+ app needed for visual map | Table view with lat/lon available |

---

## Pre-Packaging Status

All validation checks completed. The app is **ready for pre-packaging gate** (`validate-app.py --cloud`).

**Recommended next steps:**
1. Run `methodology/tools/validate-app.py outputs/2-app/cisco_its_demo --cloud`
2. Fix any failures before creating tar.gz
3. Package with `COPYFILE_DISABLE=1 tar czf ...`
