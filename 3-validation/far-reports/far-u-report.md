# FAR-U Report — K-Tables Completeness Gate
## ITS America Security Demo / cisco_its_demo

**Date:** 2026-05-12
**Checkpoint:** FAR-U (K-tables finalized)
**Gate Decision:** **PASS**

---

## K-Table Completeness Check

### K1 — Sourcetypes (3 total)

| Sourcetype | Status | props.conf | eventtypes | tags |
|---|---|---|---|---|
| cisco:cybervision:syslog | Available | PASS | PASS | PASS |
| cisco:iosxe:syslog | Available | PASS | PASS | PASS |
| cisco:ise:syslog | Gap-Demo | PASS | PASS | PASS |

### K2 — Dashboards (5 total)

| Dashboard | File | Status |
|---|---|---|
| Security Overview | security_overview.xml | PASS |
| Risk Correlation | risk_correlation.xml | PASS |
| Cyber Vision Events | cyber_vision_events.xml | PASS |
| Cabinet Status | cabinet_status.xml | PASS |
| Asset Map | asset_map.xml | PASS |

### K3 — Alerts (4 total)

| Alert | savedsearches.conf | Status |
|---|---|---|
| Cabinet Physical Breach Risk | present | PASS |
| New OT Device Detected | present | PASS |
| Port Scan in OT Network | present | PASS |
| High Risk Correlation Score | present | PASS |

### K4 — Lookups (2 total)

| Lookup | CSV | transforms.conf | Status |
|---|---|---|---|
| device_locations | PASS | PASS | PASS |
| risk_weights | PASS | PASS | PASS |

### K5 — Macros (5 total)

| Macro | macros.conf | Status |
|---|---|---|
| its_risk_window | PASS | PASS |
| its_cv_index | PASS | PASS |
| its_network_index | PASS | PASS |
| its_cv_security_events | PASS | PASS |
| its_door_alarms | PASS | PASS |

### K6 — Indexes (2 total)

| Index | Routing Rule | Status |
|---|---|---|
| cisco_its_security | route_cv_to_security in transforms.conf | PASS |
| cisco_its_network | route_iosxe_to_network in transforms.conf | PASS |

---

## Gap Coverage

| Gap Source | Sourcetype | Simulator | gap-analysis.md Planned |
|---|---|---|---|
| Cisco ISE | cisco:ise:syslog | Generator planned | Yes |

---

## Pipeline Traceability

| Business Ask | Data Source | Key Fields | Dashboard | Alert |
|---|---|---|---|---|
| Physical breach correlation | cisco:iosxe:syslog + cisco:cybervision:syslog | alarm_state, SCVEventtype | Risk Correlation | Cabinet Physical Breach Risk |
| New device detection | cisco:cybervision:syslog | SCVEventtype=new_component | Cyber Vision Events | New OT Device Detected |
| Port scan detection | cisco:cybervision:syslog | SCVEventtype=port_scan | Cyber Vision Events | Port Scan in OT Network |
| Risk scoring | both | risk_score, time_delta | Risk Correlation, Security Overview | High Risk Correlation Score |

---

## Gate Decision: PASS

Zero Critical, zero High findings. All K-tables complete and traceable from business asks through pipeline to outcomes.
