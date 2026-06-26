# Solution Overview — ITS America Security Demo
## cisco_its_demo v1.0.0 | Splunk Cloud (Victoria)

---

## 1. Architecture Overview

The ITS America Security Demo solution correlates physical security events from Cisco IE3400 industrial switches with OT network security events from Cisco Cyber Vision. The result is a risk-based dashboard suite that surfaces combined physical+cyber threats in real time.

```
┌─────────────────────────────────────────────────────────────┐
│               Roadways Cabinet (Field Site)                 │
│  Cisco IE3400 ──────────────── Cisco Cyber Vision          │
│  (Door alarm syslog)           (OT/IoT DPI syslog)         │
└────────────────────┬────────────────────────┬───────────────┘
                     │ syslog UDP              │ syslog UDP
                     ▼                         ▼
              ┌─────────────────────────────────────┐
              │        Splunk Cloud HEC             │
              │   cisco_its_network  cisco_its_security │
              └─────────────────────────────────────┘
                     │
                     ▼
              ┌─────────────────────────────────────┐
              │       cisco_its_demo App            │
              │  props.conf → CIM field mapping     │
              │  macros.conf → its_risk_window      │
              │  savedsearches.conf → 4 alerts      │
              │  5 Dashboard Studio dashboards      │
              └─────────────────────────────────────┘
```

---

## 2. Data Sources (K1)

| Sourcetype | Device | Format | Index | Status |
|---|---|---|---|---|
| `cisco:cybervision:syslog` | Cisco Cyber Vision (10.100.114.6) | CEF via syslog | `cisco_its_security` | Available |
| `cisco:iosxe:syslog` | IE3400 / IR1101 (192.168.205.2) | IOS-XE syslog | `cisco_its_network` | Available |
| `cisco:ise:syslog` | Cisco ISE | Syslog/CEF | `cisco_its_security` | Gap-Demo |

---

## 3. Dashboards (K2)

| Dashboard | Filename | Purpose |
|---|---|---|
| Security Overview | security_overview.xml | KPIs + event timeline + live feed of all security events |
| Risk Correlation | risk_correlation.xml | **Headline demo dashboard** — correlated door+CV events with tunable time window |
| Cyber Vision Events | cyber_vision_events.xml | Detailed explorer for all CV events: port scans, new devices, security alerts |
| Cabinet Status | cabinet_status.xml | IE3400 door state, network health, IOS-XE event history |
| Asset Map | asset_map.xml | Device inventory with location data and cabinet zone grouping |

---

## 4. Alerts (K3)

| Alert | Trigger | Severity |
|---|---|---|
| Cabinet Physical Breach Risk | Door open AND CV security event within `its_risk_window` | 5 (critical) |
| New OT Device Detected | `SCVEventtype=new_component` | 4 (error) |
| Port Scan in OT Network | `SCVEventtype=port_scan` | 4 (error) |
| High Risk Correlation Score | Correlated events with risk_score >= 80 | 5 (critical) |

---

## 5. Key Design Decisions

### Tunable Risk Window
The `its_risk_window` macro (default: 15 minutes / 900 seconds) controls the temporal correlation window for physical+cyber event pairing. This is the primary demo value prop — organizations can tune their risk tolerance without modifying SPL.

### CIM Compliance
- Cyber Vision events map to **Network Traffic** and **Intrusion Detection** data models
- IOS-XE events map to **Network** and **Change** data models
- ISE events map to **Authentication** data model

### Gap-Demo Coverage
`cisco:ise:syslog` is a Gap-Demo sourcetype — full pipeline artifacts exist but live data requires a Cisco ISE deployment. The simulator provides realistic test events.

---

## 6. Indexes

| Index | Purpose | Retention |
|---|---|---|
| `cisco_its_security` | Cyber Vision + ISE events | 90 days |
| `cisco_its_network` | IE3400 IOS-XE events | 90 days |
