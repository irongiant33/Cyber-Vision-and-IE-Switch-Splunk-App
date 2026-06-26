# ITS America Security Demo — Solution Outputs
## cisco_its_demo v1.0.0 | Splunk Cloud

---

## What This Is

A Splunk Cloud app that correlates Cisco IE3400 cabinet door-open alerts with Cisco Cyber Vision OT network security events into a configurable risk-based dashboard suite. Built using the VISTA methodology for the ITS America Security Demo engagement.

**Headline demo value:** Physical + cyber event correlation with a tunable risk window — demonstrating how door opens coinciding with OT port scans are surfaced as high-risk incidents in under 5 minutes.

---

## Quick Navigation

| Directory | Contents |
|---|---|
| `0-enrichment/` | Phase 0: Enriched inputs + research log |
| `1-discovery/` | Phase 1: Discovery report, K-tables, solution brief, pipeline map |
| `2-app/cisco_its_demo/` | Phase 2: Complete Splunk app (deploy this) |
| `3-validation/` | Phase 2: Validation artifacts + FAR reports |
| `4-documentation/` | Phase 3: User guide, admin guide, runbook, gap analysis, etc. |
| `5-packaging/` | Phase 3: AppInspect-ready tar.gz + reference configs |
| `6-simulator/` | Phase 3: Data simulator for demo/testing |
| `CHECKLIST.md` | Build progress tracker |

---

## Dashboards (K2)

| Dashboard | File | Description |
|---|---|---|
| Security Overview | security_overview.xml | All-up KPIs + event timeline + live feed |
| **Risk Correlation** | risk_correlation.xml | **Headline demo dashboard** — correlated door+CV events, tunable time window |
| Cyber Vision Events | cyber_vision_events.xml | Deep-dive CV event explorer: port scans, new devices, security alerts |
| Cabinet Status | cabinet_status.xml | IE3400 door state, interface health, IOS-XE event history |
| Asset Map | asset_map.xml | Device inventory with cabinet zone and location data |

---

## Architecture

```
Cisco IE3400 (door alarms) ──┐
                              ├──► Splunk Cloud HEC ──► cisco_its_demo App ──► Dashboards
Cisco Cyber Vision (OT DPI) ─┘                                               ──► Alerts
```

**Correlation logic:** Door open event (`%ENV-3-ALARM_INPUT_TRIGGERED`) + Cyber Vision security event (`port_scan` or `new_component`) within `its_risk_window` macro (default: 15 minutes).

---

## Deployment

1. Install `5-packaging/cisco_its_demo-1.0.0.tar.gz` on Splunk Cloud
2. Create indexes `cisco_its_security` and `cisco_its_network`
3. Configure HEC tokens per `4-documentation/integration-guide.md`
4. Configure Cisco devices per `4-documentation/deployment-runbook.md`

## Testing Without Live Hardware

```bash
cd 6-simulator
pip install -r requirements.txt
# Edit config.yaml with your HEC token
python3 simulate.py --scenario critical_event --dry-run   # Test first
python3 simulate.py --scenario critical_event --count 10  # Send events
```

---

## Validation Status

| Gate | Result |
|---|---|
| FAR-R (Phase 1 quality) | PASS |
| FAR-U (K-tables completeness) | PASS |
| FAR-F (fsd-completed consistency) | PASS |
| FAR-B (Phase 2 build quality) | PASS |
| validate-app.py --cloud | **34 passed, 0 failed** |
