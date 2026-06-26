# Discovery Report — ITS America Security Demo
## VISTA Phase 1 Deliverable

**Customer:** ITS America Security Demo  
**Engagement:** ITS America 2026 Conference  
**Date:** 2026-05-12  
**Prepared by:** VISTA AI  
**Version:** 1.0  

---

## Section A: Business Context

The ITS America 2026 conference is a high-visibility venue where transportation agencies, technology partners, and integrators converge to evaluate next-generation intelligent transportation systems (ITS). Within that forum, the ITS America Security Demo positions Cisco and Splunk as joint leaders in converged IT/OT security for roadside and cabinet-class infrastructure. The demonstration is intentionally grounded in a relatable “roadways cabinet” story: an Intelligent Transportation System (ITS) edge enclosure houses switching, power, environmental monitoring, and connectivity for devices that directly support public safety and mobility outcomes.

In this narrative, physical integrity of the cabinet is as operationally important as digital integrity of the connected OT network. A maintenance door opening may be legitimate—or it may coincide with unauthorized activity such as reconnaissance or lateral movement on the adjacent OT segment. By unifying Cisco Industrial Ethernet (IE3400) environmental alarm telemetry with Cisco Cyber Vision detections derived from passive deep packet inspection, Splunk becomes the decision-support layer that fuses physical context with OT security telemetry. This is not merely log collection; it is correlation across control planes that historically live in separate teams, tools, and mental models.

The partnership storyline emphasizes repeatable enterprise patterns: standardized sourcetypes, cloud-native Splunk operations on Splunk Cloud (Victoria Experience), and Splunk’s extensibility (macros, lookups, configurable risk scoring) so each public agency can tune time windows and weights to local policy. The demo shows a realistic architecture—IE3400 IOS-XE syslog, Cyber Vision CEF over syslog, and optional Cisco ISE authentication telemetry—rather than synthetic dashboards disconnected from field constraints.

Finally, the scenario reinforces an outcomes-driven message for transportation and smart-infrastructure stakeholders: shorten the interval from “something changed in the environment” to “we can explain it with evidence,” while preserving auditability for regulators and cyber insurance conversations. The discovery artifacts below translate that storyline into a concrete technical inventory for Phase 2 build activities.

## Section B: Problem Statement

Transportation edge environments generate heterogenous telemetry—switch syslog, OT security analytics, identity services, and asset metadata—that often lands in different operational silos. Analysts attempting to understand whether a cabinet breach coincides with malicious network behavior typically pivot manually across consoles, exporting CSV fragments or relying on ticket narratives. That human-driven correlation does not scale across thousands of intersections and remote cabinets, and it fails under incident-time pressure when seconds matter for containment decisions.

Organizations also differ materially in acceptable risk posture: one agency may require immediate escalation when a door opens within minutes of any Cyber Vision “new component” observation, while another may emphasize port-scanning behavior against specific OT subnets. A demo that hard-codes a single correlation window or a single severity ladder would undermine credibility with enterprise buyers. The ITS America engagement therefore requires a tunable correlation primitive—implemented as the macro `its_risk_window` (default **15m**)—and a transparent risk model that can be adjusted through lookups (`risk_weights`) without rewriting core searches.

The specific demonstration scenario is directional and repeatable: an **IE3400 cabinet door-open** syslog (`%ENV-3-ALARM_INPUT_TRIGGERED`) occurs in temporal proximity to **Cyber Vision security events** such as **port scan** (`SCVEventtype=port_scan`) or **new device** (`component_new` / “new component” inventory-class telemetry). Splunk must identify co-occurrence within the configured window, compute or surface a **risk score**, and drive an **alert** that an operator can explain with cited evidence fields (IPs, MACs, sensor IDs, center IDs). Secondary narrative support may include Cisco ISE failed authentication attempts (Gap-Demo) aligned to the same OT endpoints to illustrate identity context—without claiming production availability until confirmed.

## Section C: Data Sources & Sample Events

### C1: cisco:cybervision:syslog

**Description:** Cisco Cyber Vision exports security and inventory observations, encoded as ArcSight Common Event Format (CEF), encapsulated in syslog. The Center observed in live screenshots is the event source host. These events are ingested into Splunk with `sourcetype=cisco:cybervision:syslog`.

**Format:** Syslog-wrapped CEF. The raw message includes a syslog preamble (timestamp, originating host), an ISO-8601 telemetry timestamp emitted by the Center, the process tag `cybervision[1]:`, the `CEF:` payload, and a key=value extension section containing OT-specific fields such as comparators (`cmp-a`, `cmp-b`), MAC addresses, protocols, and Cyber Vision object identifiers.

**Connection details (confirmed from screenshots / workshop notes):**
- **Originating host (Center management):** `10.100.114.6`
- **Transport:** Syslog over **UDP**
- **Port (lab configuration):** **516** [GAP: confirm standard vs. org-specific Syslog NG / SC4S port mapping in production; demo used UDP/516 as cited]
- **Splunk path:** Syslog collector → **HTTP Event Collector (HEC)** forwarding normalization to Splunk Cloud (Victoria) [GAP: exact HEC endpoint / token naming in `inputs`-equivalent Cloud configuration]

**Sample event — Port scan (confirmed):**

```
May 11 13:04:35 10.100.114.6 2026-05-11T17:03:37.670530+00:00 Center cybervision[1]: CEF:0|Cisco|Cyber Vision|1.0|port_scan|Port scan detection[3]|cat=Security Events msg=Port scan detected by 192.168.205.4 on 192.168.205.3 cmp-a-mac=dc:a6:32:c0:82:af cmp-b-mac=00:04:81:00:aa:8a cmp-a=192.168.205.4 cmp-b=192.168.205.3 SCVEventtype=port_scan SCVPortScanDetailsProtocol=TCP SCVPortScannerComponentId=d1d94132-f775-5b10-9b49-4d240db0193d center-id="423cee82-cf24-280b-5fb1-343905072739"
```

**Sample event — New component / new device (confirmed):**

```
May 12 00:59:25 10.100.114.6 2026-05-12T05:00:02.538001+00:00 Center cybervision[1]: CEF:0|Cisco|Cyber Vision|1.0|component_new|New component detected[2]|cat=Inventory Events msg=New component detected on the network: IP 192.168.197.21, MAC 00:14:22:01:13:00 smac=00:14:22:01:13:00 SCVComponentId=594b11ab-34b0-57ef-a517-5f7c66774fd SCVComponentName=Unnamed component SCVSensorId=b738f1a5-7b60-4da8-a34e-3e0461e3d4e3 center-id="442cd5dc-2d8d-3e11-053a-fccd56314014"
```

**Parsing notes:** Splunk should treat CEF extensions as `KV_MODE=auto`-friendly key=value pairs once the CEF prefix is parsed or preserved; field aliasing should normalize comparator IPs to Splunk-friendly names where appropriate for correlation (`src`, `dest`, or custom `ot_src_ip` / `ot_dest_ip`). [GAP: exact TA vs. custom props for CEF extension flattening]

### C2: cisco:iosxe:syslog

**Description:** Cisco IOS-XE on the IE3400 industrial switch emits standard syslog for operational, environmental, and configuration events. The demonstration focuses on physical cabinet monitoring via IOS environment alarm inputs wired to a door sensor.

**Format:** Traditional IOS-XE syslog: priority/facility prefix, device timestamp, hostname, followed by the `%FACILITY-SEVERITY-MNEMONIC:` pattern and human-readable text.

**Connection details (confirmed / lab inventory):**
- **Device:** IE3400 (`IE3400_3AMV` in broader topology); **management IP** `192.168.205.2`
- **Transport:** Syslog (UDP typical) to collector → HEC → Splunk Cloud [GAP: confirm TLS syslog vs. UDP in production]
- **Splunk assignment:** `sourcetype=cisco:iosxe:syslog`, indexed per routing table (network index)

**Sample event — Cabinet door trigger (confirmed format):**

```
%ENV-3-ALARM_INPUT_TRIGGERED: Alarm input 1/1 Cabinet Door is triggered
```

**Full syslog line (as cited in workshop materials):**

```
<131>May 11 14:25:03 192.168.205.2 2026-05-11: %ENV-3-ALARM_INPUT_TRIGGERED: Alarm input 1/1 Cabinet Door is triggered
```

**Operational interpretation:** `ENV` facility, severity `3` (typically “error” class in IOS mnemonic scale—confirm per IOS-XE reference), mnemonic `ALARM_INPUT_TRIGGERED`. The string encodes **alarm input 1/1** and a **Cabinet Door** label suitable for extraction into structured fields (`alarm_input`, `alarm_description`).

### C3: cisco:ise:syslog [AI-SUGGESTED, Gap-Demo]

**Description:** Cisco Identity Services Engine (ISE) can emit operational and authentication diagnostics suitable for syslog ingestion. For ITS America, ISE is included as a **Gap-Demo** source to enrich the story: failed RADIUS authentications against the IE3400 or adjacent access layer may contextualize suspicious OT endpoint behavior.

**Format:** Delimited syslog-style line with human-readable OPERATION message and comma-separated diagnostic attributes (as suggested—**not confirmed** from a live Splunk screenshot in this engagement package).

**Connection details (proposed):**
- **Origin:** `192.168.200.10` (suggested lab ISE PSN/management representation)
- **Transport:** Syslog → collector → HEC
- **Splunk assignment:** `sourcetype=cisco:ise:syslog` (proposed), **index** `cisco_its_security`

**Sample event (AI-suggested):**

```
May 11 10:00:00 192.168.200.10 CISE_Failed_Attempts 0000000001 1 0 2026-05-11 10:00:00.123 +00:00 0000000001 5400 NOTICE Failed-Authentication: Authentication failed, ConfigVersionId=100, Device IP Address=192.168.205.4, DestinationIPAddress=192.168.200.10, DestinationPort=1812, UserName=unknown, Protocol=Radius, RequestLatency=1, NetworkDeviceName=IE3400_3AMV, NetworkDeviceGroups=Device Type#All Device Types#Switches, AuthenticationMethod=MSCHAPV2, AuthenticationProtocol=EAP-PEAP, SelectedAccessService=Default Network Access, SelectedAuthorizationProfiles=DenyAccess, FailureReason=24408 User authentication against Active Directory failed since user has invalid credentials, NetworkDeviceProfileName=Cisco
```

**Gap-Demo disclaimer:** Validate field breaks, timestamp formats, and event generator names against a real ISE export before production props.conf finalization.

## Section D: Metrics & Thresholds

**Risk score bands (0–100 scale, configurable weights via `risk_weights.csv`):**
- **0–40 — Low:** Observable activity, no compounding factors within correlation window; informational monitoring.
- **40–60 — Medium:** Single notable signal or weak temporal overlap; operator review during business hours.
- **60–80 — High:** Strong temporal overlap (e.g., door + OT threat) or high-weight event class with corroboration.
- **80–100 — Critical:** Severe combination (e.g., physical breach signal plus active reconnaissance against safety-adjacent OT host) or policy-defined “immediate” patterns.

**Time correlation windows (`its_risk_window` macro):**
- **Default:** `15m` (engagement standard)
- **Supported organizational options:** `5m`, `15m`, `30m`, `60m`  
  [GAP: enforce allowed set via Splunk drop-down vs. free-text admin macro edit]

**Event severity mapping (Cyber Vision CEF `severity` field):** CEF severity is a string integer in the CEF header (position 7 in CEF). Map to enterprise response tiers for Splunk alerting and dashboard color logic (status colors remain standard red/amber/green in dashboards):
- **0–3:** **Low** — Inventory-only changes, baseline noise acceptable; typically **informational** (`alert.severity` 1–2) unless compounded.
- **4–6:** **Medium** — Potentially malicious patterns requiring analyst queue; **warning** (`alert.severity` 3).
- **7–8:** **High** — Aggressive scanning or expansion behaviors; **error** (`alert.severity` 4).
- **9–10:** **Critical** — Organization-defined catastrophic patterns (e.g., safety-adjacent asset compromise indicators) — **critical** (`alert.severity` 5).

**Concrete examples from confirmed samples:** `Port scan detection[3]` implies CEF severity **3** (Low tier without compounding). `New component detected[2]` implies severity **2** (Low tier as a standalone inventory signal).

## Section E: Source Availability Assessment

| Sourcetype | Source system | Status | Evidence |
|------------|---------------|--------|----------|
| `cisco:cybervision:syslog` | Cisco Cyber Vision Center `10.100.114.6` | **Available** | Splunk screenshots + raw CEF samples in this document |
| `cisco:iosxe:syslog` | Cisco IE3400 IOS-XE `192.168.205.2` | **Available** | Door alarm syslog format confirmed |
| `cisco:ise:syslog` | Cisco ISE (proposed) | **Gap-Demo** | AI-suggested sample only; live Splunk screenshot not confirmed for this sourcetype |

## Section F: Integration Architecture

**End-to-end data flow (conceptual):**

1. **IE3400 (IOS-XE)** emits cabinet and operational syslog to a **syslog receiver** (on-prem aggregator or lightweight collector VM). The collector forwards structured events to **Splunk Cloud via HEC** using a token scoped to the transportation demo partition.
2. **Cyber Vision Center** emits CEF syslog to the same or parallel syslog receiver path; HEC forwarding preserves host/origin metadata (`host=10.100.114.6` or derived `center-id`).
3. **Cisco ISE (Gap-Demo)** emits authentication/operations logs via syslog; same collector tier and HEC path, with **sourcetype override** at ingest or transform.

**Transport protocols & ports (demo lab):**
- **UDP Syslog** from network devices and Cyber Vision to collector: **514/516** [GAP: standardize on SC4S vs. direct HEC architecture for production]
- **Splunk ingest API:** **HTTPS HEC** `443` to Splunk Cloud Victoria deployment [GAP: customer-specific deployment FQDN]

**Index destinations (target design):**
- **`cisco_its_security`:** Cyber Vision CEF (`cisco:cybervision:syslog`), ISE (`cisco:ise:syslog` Gap-Demo), and correlated “security findings” summaries if implemented as summary indexing in Phase 2 [GAP: confirm summary index strategy].
- **`cisco_its_network`:** IE3400 IOS-XE (`cisco:iosxe:syslog`) and other OT L2/L3 infrastructure syslog as expanded later.

**Correlation logic placement:** Search-time macros join events across indexes using `its_cv_index` and `its_network_index`, anchored on `its_risk_window` for `transaction`, `stats`+`streamstats`, or `join` avoidance patterns per SPL standards.

## Section F1: Field Inventory

The authoritative expanded table is duplicated in `fsd-completed.md` Section F1 for Phase 2 build traceability. Summary by sourcetype:

| Field group | `cisco:cybervision:syslog` | `cisco:iosxe:syslog` | `cisco:ise:syslog` (Gap) |
|-------------|---------------------------|----------------------|---------------------------|
| Core | `_time`, `host`, `source`, `sourcetype`, `index` | same | `_time`, `host`, `source`, `sourcetype` |
| CEF header | `cef_version`, `device_vendor`, `device_product`, `device_version`, `event_class_id`, `event_name`, `severity` (normalize from Splunk CEF `name` if required) | — | — |
| CEF extension / IO | `msg`, `cat`, `SCVEventtype`, comparator IPs/MACs, scan fields, component fields, `center-id` | IOS `facility`, `severity_num`, `mnemonic`, `module`, alarm extracts | ISE identifiers, IPs, user, auth fields, failure text |

**Extraction expectations:** IOS-XE door event must parse **`alarm_input`** (e.g., `1/1`) and **`alarm_description`** (`Cabinet Door`). Link and config events should remain parse-compatible for future expansion (`interface`, `interface_state`, `config_user`). [GAP: confirm additional IE3400 models’ mnemonic variants]

## Section G: Gaps & Assumptions

| ID | Gap / Assumption | Impact | Owner |
|----|------------------|--------|-------|
| G-01 | **Index names** finalized but **not** validated against customer naming standards | Routing transforms may require adjustment | Splunk Admin |
| G-02 | **Geo coordinates** for cabinet and intersection not provided | Map panels / `device_locations` lat-long may be placeholders | Customer |
| G-03 | **ISE** syslog format unconfirmed (**Gap-Demo**) | Props / extractions may change when live samples arrive | Security Engineering |
| G-04 | **IR1101** upstream router syslog not in confirmed sourcetypes | WAN edge narratives incomplete | Network Ops |
| G-05 | **Camera / VMS** API or syslog not confirmed | Video corroboration not in scope for Phase 2 unless added | Physical Security |
| G-06 | **HEC tokens** and **collector** standardization TBD | Deployment runbook incomplete | Splunk + Cisco teams |
| G-07 | **Exact Splunk Cloud Victoria** stack URL / tenant constraints | Documentation placeholders | Customer |

## Section H: Stakeholder Requirements

This section reflects **`fsd-inputs` Section 3.2** persona expectations as adapted for the transportation cabinet scenario.

**Operations Manager**
- Single-pane operational credibility: **door status**, **nearby OT asset behavior**, and **open incidents** on one executive-friendly dashboard.
- Ability to explain alerts to non-cyber stakeholders with **plain-language titles** and **clear timelines** bounded by `its_risk_window`.
- Reporting suitable for after-action reviews post-conference (exportable evidence).

**Maintenance Technician**
- Rapid discrimination between **authorized maintenance** (expected door open windows) vs. **unexpected** activity (door open with hostile network pattern).
- Visibility into **which cabinet**, **which intersection asset**, and **who was scheduled** [GAP: integrate work order feed—not in confirmed scope].
- Mobile-friendly drilldown paths [GAP: confirm Mobile vs. laptop demo posture].

**IT Security Analyst**
- Full fidelity **raw events** with **CEF fields** preserved for threat hunting.
- Tunable **risk scoring** via `risk_weights.csv` and **time window** via `its_risk_window`.
- Alerts that avoid **notification storms** with suppression on `center-id` + asset composite keys.
- Correlation queries that obey Splunk best practices (**no** `join` unless absolutely necessary).

## Section I: Success Criteria

| ID | Criterion | Measurement |
|----|-----------|-------------|
| SC-01 | Demo executes end-to-end without Splunk UI errors | Zero dashboard load errors in rehearsal logs |
| SC-02 | Correlation visible within **30 seconds** of door-open event in lab replay | Timer from injected door syslog to dashboard panel refresh |
| SC-03 | **Risk score** rendered on Correlation dashboard with explainable factors | Panel shows numeric score + top contributing fields |
| SC-04 | **Macro `its_risk_window`** modification changes correlation outputs without code deploy | Admin updates macro default; saved searches reflect new window |
| SC-05 | At least **three** sourcetype panels individually validate (two Available + one Gap-Demo simulated) | Search verifies event counts |
| SC-06 | **Alert** “Cabinet Physical Breach Risk” triggers once per scripted scenario | Alert fires in alerting workflow or shown as notable event |

## Section J: Infrastructure Requirements

### J1: Splunk Indexes Required

| Index | Purpose | Sourcetypes | Retention (proposal) | Sizing note |
|-------|---------|-------------|----------------------|-------------|
| `cisco_its_security` | OT security analytics + identity (Gap) | `cisco:cybervision:syslog`, `cisco:ise:syslog` | **90 days** hot; **180 days** frozen path [GAP: customer compliance] | Low GB/day lab; scale with DPI volume in production |
| `cisco_its_network` | Network infrastructure syslog | `cisco:iosxe:syslog` | **90 days** | Moderate GB/day; burst during storm events |

**Frozen / archive:** [GAP: customer-specific archive to S3/Azure]

### J2: Infrastructure Gaps

- **ISE:** Not confirmed in Splunk; requires onboarding plan if promoted from Gap-Demo.
- **Camera / VMS API:** Not confirmed; treat as future integration.
- **Geo coordinates:** Required for `device_locations.csv` realism (cabinet lat/long).
- **PKI / TLS syslog:** [GAP: decide whether industrial endpoints will authenticate syslog.

## Section K: Discovery Manifest

### K1: Sourcetype Inventory

| Sourcetype | Index | Vendor / Model | Format | Status | HEC token (proposal) | props.conf complexity |
|------------|-------|----------------|--------|--------|------------------------|------------------------|
| `cisco:cybervision:syslog` | `cisco_its_security` | Cisco Cyber Vision Center | CEF-in-syslog | Available | `hec-cv-its` [GAP: provision] | High (CEF + KV) |
| `cisco:iosxe:syslog` | `cisco_its_network` | Cisco IE3400 (IOS-XE) | IOS syslog | Available | `hec-iosxe-its` [GAP: provision] | Medium |
| `cisco:ise:syslog` | `cisco_its_security` | Cisco ISE | Syslog (custom) | Gap-Demo | `hec-ise-its` [GAP: provision] | Medium–High |

### K2: Dashboard Inventory

| Dashboard name | Filename | Description | Primary sourcetypes | Viz count (est.) | Priority |
|----------------|----------|-------------|---------------------|------------------|----------|
| Transportation Security Overview | `its_transport_security_overview.xml` | Executive rollup: open risks, recent CV events, door status | `cisco:cybervision:syslog`, `cisco:iosxe:syslog` | 11 | P0 |
| Cabinet Physical Access | `its_cabinet_physical_access.xml` | IE3400 environmental alarms, door timeline | `cisco:iosxe:syslog` | 9 | P0 |
| Cyber Vision OT Threats | `its_cybervision_ot_threats.xml` | Port scans, new components, top endpoints | `cisco:cybervision:syslog` | 10 | P0 |
| Correlation & Risk Score | `its_correlation_risk_score.xml` | Demonstrates `its_risk_window` correlation & scoring | All three | 12 | P0 |
| ISE Authentication Anomalies (Gap) | `its_ise_authentication_anomalies.xml` | Failed auth context for OT hosts | `cisco:ise:syslog` | 8 | P1 |

### K3: Alert Inventory

| Alert name | Description | Sourcetypes | Trigger condition | Severity (Splunk) | Cron schedule |
|------------|-------------|-------------|-------------------|-------------------|---------------|
| Cabinet Physical Breach Risk | Door open + CV security telemetry within macro window | `cisco:iosxe:syslog`, `cisco:cybervision:syslog` | Risk composite triggers when unioned evidence crosses policy | 4 (error) | `*/5 * * * *` |
| New OT Device Detected | Inventory class component observation | `cisco:cybervision:syslog` | `SCVEventtype` / signature matches new component pattern | 3 (warn) | `*/5 * * * *` |
| Port Scan in OT Network | Reconnaissance behavior | `cisco:cybervision:syslog` | `event_class_id=port_scan` OR `SCVEventtype=port_scan` | 4 (error) | `*/5 * * * *` |
| High Risk Correlation Score | Numeric risk threshold breach | Multiple | Aggregated risk score > 80 | 5 (critical) | `*/5 * * * *` |

### K4: Lookup Inventory

| Lookup | File | Key fields | Est. rows | Update frequency |
|--------|------|------------|-----------|------------------|
| Device locations | `device_locations.csv` | `asset_id`, `host`, `ip`, `mac`, `intersection_id`, `lat`, `lon`, `owner` | 12–40 | Monthly / as-built |
| Risk weights | `risk_weights.csv` | `event_class`, `weight`, `description` | 8–20 | Per release / admin |

### K5: Macro Inventory

| Macro | Definition intent | Default |
|-------|-------------------|---------|
| `its_risk_window` | Correlation span | `15m` |
| `its_cv_index` | Cyber Vision index shorthand | `cisco_its_security` |
| `its_network_index` | Network index shorthand | `cisco_its_network` |

### K6: Index Inventory

| Index | Sourcetypes | Retention | Est. daily volume |
|-------|-------------|-----------|-------------------|
| `cisco_its_security` | `cisco:cybervision:syslog`, `cisco:ise:syslog` | 90d hot | **2–8 GB/day** [GAP: measure in PoC] |
| `cisco_its_network` | `cisco:iosxe:syslog` | 90d hot | **1–4 GB/day** [GAP: measure in PoC] |

## Section L: Risk Register

| # | Risk | Probability | Impact | Mitigation |
|---|------|-------------|--------|------------|
| R-01 | Demo syslog paths diverge day-of-show | Medium | High | Rehearsal checklist + redundant collector |
| R-02 | Cyber Vision field naming drift across versions | Medium | Medium | Version pin + sample event regression test |
| R-03 | Splunk Cloud ingest latency spikes | Low | High | Local buffer on collector; reduce burst sizes |
| R-04 | ISE Gap-Demo confuses audience (“is it live?”) | Medium | Medium | Label dashboard panels “Simulated / Gap-Demo” |
| R-05 | Compliance concerns about passive DPI descriptions | Low | Medium | Legal slide + passive-only messaging alignment |

## Section M: Phased Rollout Plan

**Phase 1 — ITS America demo hardening (2026-05 through conference):**  
Finalize HEC paths, props, tags for **Available** sourcetypes; implement correlation macro pattern; deliver five dashboards and four alerts; label Gap-Demo content clearly.

**Phase 2 — Production pilot (post-conference, single agency):**  
Introduce hardened RBAC, alert suppression tuning, add **confirmed** ISE, expand router telemetry (IR1101), formalize retention and compliance documentation.

**Phase 3 — Multi-city scale-out:**  
Repeatable onboarding kits per city, centralized content version control, optional ES/DRP integrations [GAP: product selection], expansion to additional OT protocols via Cyber Vision.

---

*End of Discovery Report v1.0 — ITS America Security Demo*
