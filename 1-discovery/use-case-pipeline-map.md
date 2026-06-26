# Use Case Pipeline Map — ITS America Security Demo

**Engagement:** ITS America Security Demo  
**App ID:** `cisco_its_demo`  
**Target platform:** Splunk Cloud  
**Vertical:** Transportation / Smart Infrastructure  

## Overview

This document maps each business question from the ITS America security demonstration to the end-to-end data pipeline: sources, search logic, dashboards, alerts, and stakeholder outcomes. The demonstration emphasizes **correlated physical cabinet access** (Cisco IE3400 syslog) with **OT security telemetry** (Cisco Cyber Vision CEF syslog), with optional expansion to **Cisco ISE** access events where deployed. Live ingestion into Splunk for the Cyber Vision and IE3400 sourcetypes was confirmed for the demo window (May 5–12, 2026).

---

## Lane Matrix

### UC1: Cabinet Physical Breach Risk Correlation

| Column | Value |
|--------|--------|
| **Use Case ID** | UC1 |
| **Business Ask** | Was the door opening suspicious—did anything happen on our network at the same time? |
| **Stakeholder** | IT Security |
| **Data Source** | `cisco:iosxe:syslog` (IE3400 cabinet door alarm); `cisco:cybervision:syslog` (OT security events). Indexes: `cisco_its_network`, `cisco_its_security`. |
| **SPL Pipeline** | See block below |
| **Dashboard** | `risk_correlation.xml` |
| **Alert** | Cabinet Physical Breach Risk |
| **Outcome** | Correlated physical and cyber timestamps with a **risk score** and **time delta** for triage and escalation. |
| **Demo Script** | “Watch what happens when we open the cabinet door and scan the network—Splunk immediately shows the correlation and scores the risk.” |

**SPL Pipeline (pipe-per-line):**

```spl
(index=cisco_its_security sourcetype="cisco:cybervision:syslog")
OR (index=cisco_its_network sourcetype="cisco:iosxe:syslog")
| eval log_type=if(sourcetype="cisco:iosxe:syslog","door_open","cv_security")
| eval event_time=_time
| stats min(eval(if(log_type="door_open",event_time,null()))) AS door_time,
        min(eval(if(log_type="cv_security",event_time,null()))) AS cv_time BY host
| eval time_delta=abs(cv_time-door_time)
| eval risk_score=if(time_delta<300,100,if(time_delta<900,80,if(time_delta<3600,60,40)))
| where time_delta < 3600
| table host, door_time, cv_time, time_delta, risk_score
```

*Note:* The literals `300`, `900`, and `3600` (seconds) map to the **5-, 15-, and 60-minute** style bands in the demo. For production tuning, replace them with the **`its_risk_window`** macro arguments described below so one policy change updates dashboards and alerts together. Adjust `stats ... BY` if your deployment correlates on `device_id` or `site` instead of `host`.

---

### UC2: Unauthorized Device Detection

| Column | Value |
|--------|--------|
| **Use Case ID** | UC2 |
| **Business Ask** | Did any unknown device join our OT network? |
| **Stakeholder** | IT Security; Operations Manager |
| **Data Source** | `cisco:cybervision:syslog` (`index=cisco_its_security`) |
| **SPL Pipeline** | See block below |
| **Dashboard** | `cyber_vision_events.xml` |
| **Alert** | New OT Device Detected |
| **Outcome** | Notification and evidence when Cyber Vision reports a **new component** on the OT network. |
| **Demo Script** | “Here is every new device Cyber Vision saw—Splunk groups it so security and operations agree on what changed in the OT fabric.” |

**SPL Pipeline (pipe-per-line):**

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog" SCVEventtype=new_component
| eval device_name=coalesce(SCVComponentName,"Unknown")
| stats count BY host, device_name, SCVComponentId, msg
| sort - count
```

---

### UC3: Port Scan Detection

| Column | Value |
|--------|--------|
| **Use Case ID** | UC3 |
| **Business Ask** | Is any device on our OT network scanning other devices? |
| **Stakeholder** | IT Security |
| **Data Source** | `cisco:cybervision:syslog` (`index=cisco_its_security`) |
| **SPL Pipeline** | See block below |
| **Dashboard** | `cyber_vision_events.xml` |
| **Alert** | Port Scan in OT Network |
| **Outcome** | Aggregated scan activity with **endpoints** and **protocols** for investigation and containment planning. |
| **Demo Script** | “Port scans stand out immediately—we see which OT endpoints were involved and how often, without digging through raw syslog.” |

**SPL Pipeline (pipe-per-line):**

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog" SCVEventtype=port_scan
| stats count AS scan_count, values(SCVPortScanDetailsProtocol) AS protocols BY cmp-a, cmp-b
| sort - scan_count
```

*Note:* If your Cyber Vision export uses different endpoint field names, replace `cmp-a` and `cmp-b` with the fields present in your props and CEF mapping (quote names that contain hyphens if required by your Splunk version).

---

### UC4: Asset Health Overview

| Column | Value |
|--------|--------|
| **Use Case ID** | UC4 |
| **Business Ask** | What is the current status of all my roadway cabinet devices? |
| **Stakeholder** | Operations Manager; Maintenance Tech |
| **Data Source** | `cisco:cybervision:syslog` (`index=cisco_its_security`); `cisco:iosxe:syslog` (`index=cisco_its_network`) |
| **SPL Pipeline** | See block below |
| **Dashboard** | `security_overview.xml`; `cabinet_status.xml` |
| **Alert** | *(Supporting operational context—pair with UC1–UC3 for incident response; optional staleness or availability alerts may be added per agency policy.)* |
| **Outcome** | **Last seen** and **event volume** by sourcetype and host, with a simple **Online / Stale** status for field prioritization. |
| **Demo Script** | “Leadership and maintenance see one health pane—who is talking to Splunk lately, and who may need a field check.” |

**SPL Pipeline (pipe-per-line):**

```spl
(index=cisco_its_security sourcetype="cisco:cybervision:syslog")
OR (index=cisco_its_network sourcetype="cisco:iosxe:syslog")
| stats latest(_time) AS last_seen, count AS event_count BY sourcetype, host
| eval status=if(now()-last_seen<3600,"Online","Stale")
| sort host, sourcetype
```

---

### Optional extension — Cisco ISE [AI-SUGGESTED]

| Column | Value |
|--------|--------|
| **Use Case ID** | UC-ISE (optional) |
| **Business Ask** | Who authenticated to the network around the time of OT or physical anomalies? |
| **Stakeholder** | IT Security |
| **Data Source** | *To be confirmed per deployment* — e.g. Cisco ISE operational/log export normalized to a project sourcetype (not yet specified in this demo pack). |
| **SPL Pipeline** | *TBD after sourcetype and index contracts are finalized—must follow pipe-per-line rule.* |
| **Dashboard** | *TBD — typically `security_overview.xml` or a dedicated ISE panel.* |
| **Alert** | *TBD — e.g. failed auth spike or privileged access outside policy.* |
| **Outcome** | **Access-layer context** adjacent to UC1–UC4. |
| **Demo Script** | “When ISE is in scope, Splunk can show **who** was on the wire—not just **what** the OT sensor saw.” |

---

## Data Flow Diagram

```mermaid
flowchart LR
  subgraph Edge["Roadside / OT Edge"]
    IE3400["Cisco IE3400\n Cabinet door alarm\n (%ENV-3-ALARM_INPUT_TRIGGERED)"]
    CV["Cisco Cyber Vision\n OT security events\n (CEF syslog)"]
    ISE["Cisco ISE (optional)\n Access / auth logs"]
  end

  subgraph Ingest["Ingestion"]
    SYSLOG["Syslog / forwarder"]
    HEC["Splunk HTTP Event Collector\n (Splunk Cloud)"]
  end

  subgraph Splunk["Splunk Cloud — App: cisco_its_demo"]
    IDX1["Index: cisco_its_network\n sourcetype: cisco:iosxe:syslog"]
    IDX2["Index: cisco_its_security\n sourcetype: cisco:cybervision:syslog"]
    PROPS["props.conf — parsing, timestamps,\n field aliases"]
    EVT["eventtypes.conf — logical classes\n (door open, new device, port scan, etc.)"]
    TAGS["tags.conf — CIM / OT tagging\n as applicable"]
    MACROS["macros.conf — its_risk_window\n and shared thresholds"]
    VIEWS["Dashboards:\n risk_correlation.xml,\n cyber_vision_events.xml,\n security_overview.xml,\n cabinet_status.xml"]
    ALERTS["savedsearches.conf —\n UC1–UC3 alerts"]
  end

  IE3400 --> SYSLOG
  CV --> SYSLOG
  ISE -.-> SYSLOG
  SYSLOG --> HEC
  HEC --> IDX1
  HEC --> IDX2
  IDX1 --> PROPS
  IDX2 --> PROPS
  PROPS --> EVT
  EVT --> TAGS
  MACROS --> VIEWS
  MACROS --> ALERTS
  EVT --> VIEWS
  EVT --> ALERTS
```

**ASCII (compact):**

```
IE3400 (door alarm syslog) ──► Syslog / UF ──► HEC ──► idx:cisco_its_network ──► props → eventtypes → dashboards/alerts
Cyber Vision (CEF syslog) ──► Syslog / UF ──► HEC ──► idx:cisco_its_security ──► props → eventtypes → dashboards/alerts
ISE [optional] ─────────────► (TBD path) ──► HEC ──► (TBD index/sourcetype) ──► same app layer
```

---

## Tunable Risk Window Explanation

**Macro:** `its_risk_window` (defined in `macros.conf` for app `cisco_its_demo`)

**Purpose:** Agencies differ on how close in time a **physical cabinet event** and an **OT security event** must be to warrant the same response. The macro centralizes those **seconds-based thresholds** so UC1 correlation logic, dashboards, and alerts stay aligned when operators tune policy.

**Suggested arguments (example contract):**

| Arg | Maps to UC1 demo literals | Meaning |
|-----|---------------------------|---------|
| `1` | `300` | **Immediate** band upper bound (seconds)—score 100 below this delta |
| `2` | `900` | **Near** band upper bound—score steps down through 80 |
| `3` | `3600` | **Extended** band upper bound—score steps through 60 / 40 |
| `4` | `3600` | **Maximum correlation window** — larger deltas excluded from the UC1 correlation results |

**Example macro body (illustrative — Organization A, “tight”):** arguments might resolve to `300`, `900`, `1800`, `1800` (5 min / 15 min / 30 min / 30 min max window). **Organization B, “field-realistic”:** `600`, `1800`, `3600`, `3600` (10 min / 30 min / 60 min / 60 min max window). The UC1 SPL replaces the four numeric literals in `risk_score` and `where` with `` `its_risk_window(N)` `` so both organizations tune one definition.

**Organization A — “tight tolerance” (urban, high criticality):**

- Uses short windows (for example **5–15 minutes**) so only **rapid** physical-and-cyber coincidence surfaces as a top score.
- Accepts more **isolated** physical or cyber tickets when signals fall outside the window.

**Organization B — “maintenance-realistic tolerance” (frequent vendor access, spread-out sites):**

- Uses longer windows (for example **30–60 minutes**) to catch **delayed** OT activity after a cabinet open, matching how long field work often runs.
- Trades a **broader** correlation net for **fewer missed** multi-signal stories; tightens thresholds over time using Splunk adoption feedback.

**Operational note:** Changing the macro updates every search that references it—**no SPL rewrites in each dashboard**. Document the chosen seconds in the administrator runbook so audit and compliance reviewers understand what “simultaneous” meant at the time of an event.
