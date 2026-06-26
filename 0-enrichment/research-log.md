# Research Log — ITS America Security Demo
## Phase 0 Input Enrichment

**Date:** 2026-05-12
**Researcher:** VISTA AI
**Mode:** Art of the Possible

---

## Research Session Summary

### R001 — Source Image Analysis

**Timestamp:** 2026-05-12T17:30:00Z
**Sources:** 5 customer-provided images

#### IE3400NetDiagram.png
- **Finding:** IE3400 switch (192.168.205.2) configured with ERSPAN port mirror to Cyber Vision (169.254.1.2/VLAN 2508). Door contact closure on alarm input 1/2 generates `%ENV-3-ALARM_INPUT_TRIGGERED` syslog.
- **Confidence:** HIGH (diagram annotation explicit)
- **Impact:** Confirms IOS-XE syslog is primary door-open signal source

#### RoadwaysCabinetNetDiagram.png
- **Finding:** Cabinet contains 8+ OT devices. Econolite Cobalt (192.168.205.3) is traffic signal controller — shows "Port Scan Activity" tag in Cyber Vision, indicating active scanning behavior or targeting.
- **Confidence:** HIGH (CV UI screenshot)
- **Impact:** Econolite is both a CV-monitored asset and a port scan participant — key for demo narrative

#### SplunkSPL screenshots (3 images)
- **Finding:** Both sourcetypes (`cisco:cybervision:syslog`, `cisco:iosxe:syslog`) are ACTIVELY ingesting into this Splunk instance. This is a live demo environment, not a design-only engagement.
- **Confidence:** HIGH (timestamp in screenshots: 5/11/26–5/12/26)
- **Finding:** CEF format confirmed for Cyber Vision events. Fields: `event_class_id`, `SCVEventtype`, `SCVComponentId`, `SCVSensorId`, `cmp-a`, `cmp-b`, `cmp-a-mac`, `cmp-b-mac`, `center-id`.
- **Confidence:** HIGH (raw event visible in screenshot)
- **Impact:** props.conf EXTRACT patterns must match actual event format observed

---

### R002 — Cisco Cyber Vision Research

**Timestamp:** 2026-05-12T17:35:00Z
**Source:** Cisco Cyber Vision documentation knowledge base + screenshot validation

#### CV Syslog Event Format
- Format: CEF (Common Event Format) via UDP syslog
- Header: `CEF:0|Cisco|Cyber Vision|1.0|<event_class_id>|<event_name>|<severity>|`
- Extension: space-delimited key=value pairs
- Confirmed event classes: `port_scan`, `component_new`, `security` (general)
- **[AI-SUGGESTED]** Additional CV event classes per documentation:
  - `component_lost` — device removed from network
  - `component_vulnerability` — CVE detected on component
  - `unauthorized_protocol` — prohibited protocol detected
  - `baseline_deviation` — communication outside learned baseline
  - `firmware_change` — firmware version change detected

#### CV CIM Mapping
- `port_scan` → CIM Intrusion Detection data model (ids.attack tags)
- `component_new` → [AI-SUGGESTED] Network Traffic / Inventory (no direct CIM DM; best mapped via custom eventtype)
- Port scan events: `src` = `cmp-a`, `dest` = `cmp-b`

---

### R003 — Cisco IOS-XE Syslog Research

**Timestamp:** 2026-05-12T17:38:00Z
**Source:** Cisco IOS-XE syslog documentation + screenshot validation

#### IOS-XE Syslog Event Format
- Format: Standard BSD syslog, facility/severity prefix
- Door alarm message: `%ENV-3-ALARM_INPUT_TRIGGERED: Alarm input 1/2 [Description] is triggered`
- Breakdown:
  - `%ENV` = facility (Environmental Monitor)
  - `3` = severity (Error)
  - `ALARM_INPUT_TRIGGERED` = mnemonic
- **[AI-SUGGESTED]** Additional relevant IOS-XE event types:
  - `%LINK-3-UPDOWN` — interface up/down
  - `%LINEPROTO-5-UPDOWN` — protocol state change
  - `%SYS-5-CONFIG_I` — configuration change
  - `%SEC_LOGIN-4-LOGIN_FAILED` — authentication failure
  - `%OSPF-5-ADJCHG` — routing adjacency change

#### IOS-XE CIM Mapping
- `%ENV-3-ALARM_INPUT_TRIGGERED` → Change data model (change events)
- Interface events → Network Traffic data model
- Login failures → Authentication data model

---

### R004 — Risk Correlation Design Research

**Timestamp:** 2026-05-12T17:42:00Z
**Source:** Customer requirements analysis + VISTA Art of the Possible research mode

#### Time-Based Risk Scoring Design
- Customer requirement: "how much time passes between these two events" determines risk
- Design decision: Implement as a macro `its_risk_window` (default 15m) rather than hardcoded value
- This allows per-organization risk tolerance tuning without code changes
- Risk score formula (proposed):
  - Base risk = event type weight (from `risk_weights.csv` lookup)
  - Time decay: risk score increases as events are closer in time
  - Combined score: `if(time_delta < 60, 100, if(time_delta < 300, 80, if(time_delta < 900, 60, 40)))`
- **[AI-SUGGESTED]** Risk score bands: Critical (80-100), High (60-79), Medium (40-59), Low (<40)

#### Organization Tuning Narrative
- Organization A (low risk tolerance): sets `its_risk_window = 5m` — any door open + security event within 5 minutes = critical
- Organization B (high risk tolerance): sets `its_risk_window = 60m` — only flags if events within 60 minutes
- This is the headline demo talking point: "Define risk on YOUR terms"

---

### R005 — ITS America 2026 Conference Context [AI-SUGGESTED]

**Timestamp:** 2026-05-12T17:45:00Z
**Source:** VISTA Art of the Possible research

#### Conference Context
- ITS America Annual Meeting 2026 — Washington DC
- Audience: Transportation agencies, city IT/OT teams, transportation technology vendors
- Demo context: Physical roadways cabinet containing real ITS equipment
- Key demo narrative: "If someone breaks into your roadway cabinet and starts scanning your OT network, Splunk tells you immediately — and lets you define what 'immediately' means"

#### Regulatory Context
- **IEC 62443 relevance:** Roadways cabinets are ICS systems; physical access is a Threat Level 1 vector
- **NERC CIP relevance:** Transportation infrastructure increasingly subject to critical infrastructure protection frameworks
- Both regulations require detection of unauthorized physical and logical access

#### [AI-SUGGESTED] Additional Data Sources to Consider
1. **Cisco ISE** — if ITS cabinets use 802.1X port authentication, ISE logs would show:
   - Failed authentication attempts from new devices
   - Guest VLAN assignments (unrecognized devices)
   - Policy violations
2. **Cisco Meraki MV Camera** — if MV53X is in use (mentioned in diagram), Meraki Sense API could provide:
   - Motion detection events near cabinet
   - Person detection near cabinet
   - Integration with door open for visual confirmation
3. **Cisco DNA Center / Catalyst Center** — network health events, device inventory changes

---

## Research Confidence Summary

| Area | Confidence | Basis |
|------|-----------|-------|
| Cyber Vision CEF syslog format | HIGH | Live event screenshots |
| IOS-XE door alarm syslog format | HIGH | Diagram + IOS-XE documentation |
| Active data ingestion confirmed | HIGH | Splunk screenshot timestamps |
| ISE syslog format | MEDIUM | Documentation research only (no screenshot) |
| Risk scoring algorithm | MEDIUM | Customer requirements + VISTA design |
| Geo coordinates for devices | LOW | No coordinate data provided; demo values needed |
| Additional IOS-XE event types | MEDIUM | Documentation research |

---

## Open Questions (for customer)

1. What is the Splunk index name where the live data is ingesting? (Screenshots show `index=_x` wildcard)
2. Is Cisco ISE deployed in this environment and should it be included?
3. Are there GPS/location coordinates for the demo cabinet?
4. Is the Meraki MV53X camera actively managed and should its API be included?
5. What is the preferred risk window default for the ITS America demo presentation?
