# FAR-F Report — fsd-completed.md Internal Consistency Gate
## ITS America Security Demo / cisco_its_demo

**Date:** 2026-05-12
**Checkpoint:** FAR-F (fsd-completed.md assembled)
**Gate Decision:** **PASS**

---

## Consistency Check: fsd-completed.md vs. Build Artifacts

### Field Inventory vs. props.conf

| Sourcetype | F1 Fields | props.conf Extractions | Match |
|---|---|---|---|
| cisco:cybervision:syslog | 18 | 18 | PASS |
| cisco:iosxe:syslog | 12 | 12 | PASS |
| cisco:ise:syslog | 10 | 10 | PASS |

### Index Definitions vs. transforms.conf

| Index in fsd-completed | transforms.conf Rule | Match |
|---|---|---|
| cisco_its_security | route_cv_to_security | PASS |
| cisco_its_network | route_iosxe_to_network | PASS |

### K-table Counts vs. Actual Build

| K-table | fsd-completed Count | Actual Artifacts | Match |
|---|---|---|---|
| K1 Sourcetypes | 3 | 3 stanzas in props.conf | PASS |
| K2 Dashboards | 5 | 5 .xml files | PASS |
| K3 Alerts | 4 | 4 stanzas in savedsearches.conf | PASS |
| K4 Lookups | 2 | 2 CSV files + 2 transforms stanzas | PASS |
| K5 Macros | 5 | 5 macros in macros.conf | PASS |
| K6 Indexes | 2 | 2 routing rules | PASS |

### Cross-Reference Validation

| Cross-Reference | Check | Result |
|---|---|---|
| Dashboard SPL index names vs. K6 | cisco_its_security, cisco_its_network | PASS |
| Alert SPL sourcetypes vs. K1 | 3 sourcetypes used correctly | PASS |
| Macro references vs. macros.conf | 4 macros in dashboards/alerts | PASS |
| Lookup references vs. transforms.conf | device_locations, risk_weights | PASS |
| Dashboard nav references vs. .xml files | All 5 match | PASS |

---

## Adversary Challenges

### AC-F01: ISE as Gap-Demo Source
**Challenge:** cisco:ise:syslog is marked Gap-Demo but appears in eventtypes/tags/props.conf as first-class.
**Resolution:** This is correct per VISTA Rule 24 — Gap-Demo sources get full pipeline treatment. The simulator fills the data gap.
**Severity:** Informational

### AC-F02: Risk Correlation Logic
**Challenge:** The core use case requires events from two different indexes (cisco_its_network + cisco_its_security) within a configurable time window. The `its_risk_window` macro defaults to 900 seconds but the savedsearches.conf dispatch.earliest_time is -5m.
**Resolution:** The 5-minute cron window is sufficient to catch correlated events. The `its_risk_window` (15m) is used within the SPL correlation query itself as a lookback window, not as the alert poll interval. No conflict.
**Severity:** Low

---

## Gate Decision: PASS

Zero Critical, zero High findings. fsd-completed.md is internally consistent with all built artifacts.
