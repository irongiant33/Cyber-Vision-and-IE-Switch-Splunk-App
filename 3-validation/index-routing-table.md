# Index Routing Table — ITS Security Demo
## Phase 2 Validation Artifact V-02

**Date:** 2026-05-12

---

## Index Definitions

| Index | Sourcetypes | Retention | Est. Daily Volume | Data Class |
|-------|------------|-----------|-------------------|------------|
| `cisco_its_security` | `cisco:cybervision:syslog`, `cisco:ise:syslog` | 90 days | 5–50 MB/day | Security |
| `cisco_its_network` | `cisco:iosxe:syslog` | 90 days | 1–10 MB/day | Network |

---

## Routing Rules

| Sourcetype | Index | Routing Method | transforms.conf stanza |
|-----------|-------|----------------|----------------------|
| `cisco:cybervision:syslog` | `cisco_its_security` | transforms.conf route | `route_cv_to_security` |
| `cisco:ise:syslog` [Gap-Demo] | `cisco_its_security` | transforms.conf route | (ISE uses same index as CV) |
| `cisco:iosxe:syslog` | `cisco_its_network` | transforms.conf route | `route_iosxe_to_network` |

---

## Routing Verification

**For Splunk Cloud**, indexes must be created by the administrator before data ingestion.

```spl
| rest /services/data/indexes
| table title, currentDBSizeMB, totalEventCount, maxTime
| search title IN (cisco_its_security, cisco_its_network)
```

---

## Cross-Reference: Dashboards → Indexes

| Dashboard | Indexes Used |
|-----------|-------------|
| security_overview.xml | `cisco_its_security`, `cisco_its_network` |
| risk_correlation.xml | `cisco_its_security`, `cisco_its_network` |
| asset_map.xml | `cisco_its_security`, `cisco_its_network` |
| cyber_vision_events.xml | `cisco_its_security` |
| cabinet_status.xml | `cisco_its_security`, `cisco_its_network` |

---

## Cross-Reference: Alerts → Indexes

| Alert | Indexes Used |
|-------|-------------|
| Cabinet Physical Breach Risk | `cisco_its_security`, `cisco_its_network` |
| New OT Device Detected | `cisco_its_security` |
| Port Scan in OT Network | `cisco_its_security` |
| High Risk Correlation Score | `cisco_its_security`, `cisco_its_network` |
