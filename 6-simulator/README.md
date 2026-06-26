# ITS America Security Demo — Data Simulator

This simulator generates realistic events for all K1 sourcetypes and sends them to Splunk via HEC. It enables full demo capability without requiring live Cisco hardware connections.

---

## Sourcetype Coverage

| Sourcetype | Generator | Index | Status |
|---|---|---|---|
| cisco:cybervision:syslog | cisco_cybervision_generator.py | cisco_its_security | Covered |
| cisco:iosxe:syslog | cisco_iosxe_generator.py | cisco_its_network | Covered |
| cisco:ise:syslog | cisco_ise_generator.py | cisco_its_security | Covered (Gap-Demo) |

**Coverage: 100% of K1 sourcetypes have generators**

---

## Dashboard Coverage

| Dashboard | Data From | Coverage |
|---|---|---|
| Security Overview | All 3 generators | 100% |
| Risk Correlation | cybervision + iosxe (critical_event scenario) | 100% |
| Cyber Vision Events | cybervision generator | 100% |
| Cabinet Status | iosxe generator | 100% |
| Asset Map | Both generators (device lookups) | 100% |

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Splunk HEC

Edit `config.yaml`:
```yaml
splunk:
  hec_url: "https://your-instance.splunkcloud.com:8088"
  hec_token: "your-token-here"
```

### 3. Run a scenario

```bash
# Test without sending (dry run)
python3 simulate.py --scenario critical_event --dry-run

# Run the headline demo scenario
python3 simulate.py --scenario critical_event --count 10 --interval 2

# Run normal background traffic
python3 simulate.py --scenario normal_operations --count 50 --interval 5
```

---

## Scenarios

### normal_operations
Background OT traffic with routine auth events. Use this to populate dashboards before the demo.

### warning_escalation
New device detected + increased auth failures. Good for showing the "early warning" use case.

### critical_event ⭐ (headline demo scenario)
Door open event from IE3400 immediately followed by Cyber Vision port scan. Demonstrates the core physical+cyber correlation use case. Expected: All 4 alerts fire, Risk Correlation shows risk_score=100.

**Demo flow:**
1. Open the Risk Correlation dashboard in Splunk
2. Run: `python3 simulate.py --scenario critical_event --count 5 --interval 1`
3. Within 5 minutes, the dashboard shows 1 correlated incident with risk_score=100
4. Show the audience how adjusting the Risk Window changes the result

---

## Expected Field Values

See `../3-validation/expected-data-formats.md` for the raw event format that each generator produces.
All generated events are designed to be parsed by the props.conf extractions in the cisco_its_demo app.
