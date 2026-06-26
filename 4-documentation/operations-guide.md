# Operations Guide — ITS America Security Demo
## cisco_its_demo v1.0.0

---

## Daily Operations

### Morning Health Check (5 minutes)

1. Open **Security Overview** dashboard, set time to Last 24 Hours
2. Verify KPIs are non-zero (indicates data is flowing)
3. Check **Recent Events** table for any overnight anomalies
4. Review alert history: Settings → Triggered Alerts → Last 24 Hours

### Responding to "Cabinet Physical Breach Risk" Alert

**Trigger:** Door open event AND Cyber Vision security event within 15 minutes

**Response steps:**
1. Navigate to Risk Correlation dashboard, filter to the affected time window
2. Identify which cabinet triggered the alarm (device host field)
3. Check the CV event type — port scan is higher severity than new device
4. Check the time delta — events within 60 seconds warrant immediate physical inspection
5. If confirmed breach: follow physical security incident response procedure
6. Document in incident tracking system

**Do NOT:** Remotely reconfigure the IE3400 without change management approval.

---

## Responding to "Port Scan in OT Network" Alert

**Trigger:** `SCVEventtype=port_scan` detected by Cyber Vision

**Response steps:**
1. Navigate to Cyber Vision Events dashboard
2. Identify the scanning source (src IP) and target (dest IP)
3. Cross-reference src IP against device_locations.csv — expected or unexpected device?
4. If unknown device: open investigation
5. If known device with unexpected behavior: check device health

---

## Responding to "New OT Device Detected" Alert

**Trigger:** `SCVEventtype=new_component` — new device on OT network

**Response steps:**
1. Navigate to Cyber Vision Events → New Devices Detected table
2. Identify device by IP/MAC and name
3. Cross-reference against authorized device list
4. If authorized (planned new device): add to device_locations.csv
5. If unauthorized: escalate to OT security team

---

## Alert Tuning

### Reducing False Positives on Physical Breach Alert

If the 15-minute correlation window generates too many false positives:
1. Reduce `its_risk_window` macro to 300 (5 minutes) for tighter correlation
2. Add `| where risk_score >= 80` to alert SPL to only trigger on high-confidence correlations

### Expanding Coverage

If alerts are missing events:
1. Check dispatch.earliest_time matches cron interval (both -5m for 5-minute cron)
2. Verify index retention — old events may be purged before alert runs

---

## Domain: Physical Security

**Key dashboard:** Cabinet Status, Risk Correlation
**Primary alert:** Cabinet Physical Breach Risk
**Escalation:** Physical security team + OT engineering

## Domain: OT Network Security

**Key dashboard:** Cyber Vision Events, Security Overview
**Primary alerts:** Port Scan in OT Network, New OT Device Detected
**Escalation:** OT network team

## Domain: Identity & Access [Gap-Demo]

**Key dashboard:** Asset Map (shows device auth status when ISE available)
**Primary data:** cisco:ise:syslog (Gap-Demo — requires ISE deployment)
**Escalation:** Network access control team
