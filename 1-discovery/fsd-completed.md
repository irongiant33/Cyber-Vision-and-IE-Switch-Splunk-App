# Functional Specification Document (FSD) — Completed Inputs
## ITS America Security Demo → App `cisco_its_demo`

**Document type:** Phase 1 completed inputs (contract for Phase 2 build)  
**Customer:** ITS America 2026 Conference Demo  
**Engagement name:** ITS America Security Demo  
**App ID:** `cisco_its_demo`  
**Vertical:** Transportation / Smart Infrastructure  
**Deployment target:** Splunk Cloud (**Victoria Experience**)  
**Primary use case:** Correlate Cisco IE3400 cabinet door-open syslog with Cisco Cyber Vision security events (e.g., port scan, new device) to drive a **configurable, risk-based alert**. Correlation time span is tunable via macro `its_risk_window` (**default `15m`**).  

**Related discovery artifact:** `outputs/1-discovery/discovery-report.md`  
**Version:** 1.0  
**Date:** 2026-05-12  
**Author:** VISTA AI  

---

## 1. Scope Summary

Phase 2 SHALL implement Splunk app **`cisco_its_demo`** containing:

- Parsing / enrichment for **`cisco:cybervision:syslog`** (Available) and **`cisco:iosxe:syslog`** (Available) exactly as validated by live samples in discovery.
- Gap-Demo parsing scaffold for **`cisco:ise:syslog`** clearly labeled until live samples substitute AI-suggested format.
- **Five** Dashboard Studio dashboards (XML) and **four** correlation/security alerts.
- **Two** CSV lookups and **three** global macros supporting index abstraction and correlation windows.
- **Two** indexes: **`cisco_its_security`**, **`cisco_its_network`**.

Out of scope for Phase 2 unless promoted by customer change request: camera/VMS integration, IR1101 syslog completeness, SOAR playbooks touching Purdue L0–L2 assets.

---

## 2. Section K1 — Sourcetype Table (COMPLETE)

| K1-ID | Sourcetype | Index | Vendor / source | Collection path | Format | CIM / OT tagging target | Status | Notes |
|-------|------------|-------|-----------------|-----------------|--------|---------------------------|--------|-------|
| K1-01 | `cisco:cybervision:syslog` | `cisco_its_security` | Cisco Cyber Vision Center `10.100.114.6` | Syslog UDP/516 → collector → HEC | CEF in syslog | `ids`, `attack` for port scan; inventory events tagged per OT modeling workshop | **Available** | KV_MODE per rules: CEF-capable; props MUST preserve extension keys |
| K1-02 | `cisco:iosxe:syslog` | `cisco_its_network` | Cisco IE3400 `192.168.205.2` | Syslog → collector → HEC | IOS-XE syslog | `network` + performance/change children as later expanded | **Available** | Extract `%ENV-3-ALARM_INPUT_TRIGGERED` door semantics |
| K1-03 | `cisco:ise:syslog` | `cisco_its_security` | Cisco ISE `192.168.200.10` (suggested) | Syslog → collector → HEC | Delimited syslog (TBD) | `authentication` when validated | **Gap-Demo** | Replace extractions when live ISE samples arrive |

---

## 3. Section K2 — Dashboard Table (COMPLETE)

| K2-ID | Dashboard title | Filename (`default/data/ui/views/`) | Description | Primary sourcetypes | Est. viz count | Priority |
|-------|-----------------|-------------------------------------|-------------|---------------------|----------------|----------|
| K2-01 | Transportation Security Overview | `its_transport_security_overview.xml` | Executive KPIs: active correlations, recent scans, door activity | `cisco:cybervision:syslog`, `cisco:iosxe:syslog` | 11 | P0 |
| K2-02 | Cabinet Physical Access | `its_cabinet_physical_access.xml` | IE3400 alarm timeline, door-open streaks, top cabinets | `cisco:iosxe:syslog` | 9 | P0 |
| K2-03 | Cyber Vision OT Threats | `its_cybervision_ot_threats.xml` | Port scans, new components, comparator IP/MAC heatmaps | `cisco:cybervision:syslog` | 10 | P0 |
| K2-04 | Correlation & Risk Score | `its_correlation_risk_score.xml` | Demonstrates **`its_risk_window`** join logic and weighted risk | All three | 12 | P0 |
| K2-05 | ISE Authentication Anomalies | `its_ise_authentication_anomalies.xml` | Failed auth context for OT-relevant endpoints (Gap-Demo) | `cisco:ise:syslog` | 8 | P1 |

---

## 4. Section K3 — Alert Table (COMPLETE)

| K3-ID | Alert display name | Intent | Sourcetypes | SCHED | Trigger summary | `counttype` / `relation` / `quantity` | `alert.severity` | Suppression key proposal |
|-------|-------------------|--------|-------------|-------|-----------------|---------------------------------------|------------------|--------------------------|
| K3-01 | Cabinet Physical Breach Risk | Physical door open correlated with CV security class events inside `its_risk_window` | `cisco:iosxe:syslog`, `cisco:cybervision:syslog` | `*/5 * * * *` | Composite detection returns **>0** correlation rows | `number of events` / `greater than` / `0` | 4 | `host` + `center-id` |
| K3-02 | New OT Device Detected | Net new Cyber Vision component / inventory signal | `cisco:cybervision:syslog` | `*/5 * * * *` | `event_class_id=component_new` OR `SCVEventtype` matches `component_new` / `new_component` policy | `number of events` / `greater than` / `0` | 3 | `SCVComponentId` |
| K3-03 | Port Scan in OT Network | Reconnaissance against OT assets | `cisco:cybervision:syslog` | `*/5 * * * *` | `event_class_id=port_scan` OR `SCVEventtype=port_scan` | `number of events` / `greater than` / `0` | 4 | `cmp-a`, `cmp-b`, `center-id` |
| K3-04 | High Risk Correlation Score | Quantitative threshold for chained risk | All applicable | `*/5 * * * *` | Saved search emits rows where **`risk_score > 80`** | `number of events` / `greater than` / `0` | 5 | `host` + `risk_bin` |

### 4.1 Reference SPL — Cabinet Physical Breach Risk (illustrative Phase 2 search body)

**Rules:** every pipe on its own line; **no** `| makeresults`; use declared indexes; avoid `join` in production—this example uses **`transaction`** with `maxspan` driven by **`its_risk_window`**.

```spl
(index=`its_network_index` sourcetype="cisco:iosxe:syslog" "%ENV-3-ALARM_INPUT_TRIGGERED%" "Cabinet Door")
OR (index=`its_cv_index` sourcetype="cisco:cybervision:syslog" (event_class_id="port_scan" OR SCVEventtype="port_scan" OR event_class_id="component_new"))
| eval is_door=if(sourcetype="cisco:iosxe:syslog", 1, 0)
| eval is_cv=if(sourcetype="cisco:cybervision:syslog", 1, 0)
| eval correlator=lower(coalesce(cmp-b, cmp-a, host))
| transaction correlator maxspan=`its_risk_window` maxevents=100
| where max(is_door)=1 AND max(is_cv)=1
```

> **Note for implementers:** Tune `correlator` after props.conf normalization (e.g., align door `host` with Cyber Vision `cmp-b`). If `transaction` volume risks truncation, switch to a `streamstats` / `stats` pattern per engagement SPL standards—without introducing `join`.

### 4.2 Reference SPL — High Risk Correlation Score (illustrative)

```spl
(index=`its_network_index` sourcetype="cisco:iosxe:syslog" "%ENV-3-ALARM_INPUT_TRIGGERED%" "Cabinet Door")
OR (index=`its_cv_index` sourcetype="cisco:cybervision:syslog")
| lookup risk_weights event_class AS event_class_id OUTPUTNEW weight AS w_event
| eval w_event=coalesce(w_event, 0)
| eval risk_score=if(sourcetype="cisco:iosxe:syslog" AND match(_raw, "%ENV-3-ALARM_INPUT_TRIGGERED") AND match(_raw, "Cabinet Door"), w_event+60, w_event+10)
| stats max(risk_score) AS risk_score BY host
| where risk_score > 80
```

---

## 5. Section K4 — Lookup Table (COMPLETE)

| K4-ID | Lookup name | File (`lookups/`) | Match key | Output fields | Est. rows | Refresh |
|-------|-------------|-------------------|-----------|---------------|-----------|---------|
| K4-01 | `device_locations` | `device_locations.csv` | `ip` (primary), fallback `host` | `asset_id`, `intersection_id`, `lat`, `lon`, `owner`, `timezone` | 12–40 | Monthly |
| K4-02 | `risk_weights` | `risk_weights.csv` | `event_class` | `weight`, `description`, `notify_policy` | 8–20 | Quarterly |

---

## 6. Section K5 — Macro Table (COMPLETE)

| K5-ID | Macro name | Args | Definition (Phase 2 exact string) | Purpose |
|-------|------------|------|-----------------------------------|---------|
| K5-01 | `its_risk_window` | none | `15m` | Default correlation horizon; admins may set to `5m`, `30m`, `60m` per org policy |
| K5-02 | `its_cv_index` | none | `cisco_its_security` | Abstracts Cyber Vision + security-class indexes |
| K5-03 | `its_network_index` | none | `cisco_its_network` | Abstracts IOS-XE + network infra indexes |

**Macro stanza illustrations (for `default/macros.conf`):**

```spl
[its_risk_window]
definition = 15m

[its_cv_index]
definition = cisco_its_security

[its_network_index]
definition = cisco_its_network
```

---

## 7. Section K6 — Index Table (COMPLETE)

| K6-ID | Index | Sourcetypes | Retention (proposal) | Estimated daily ingest | Frozen / archive |
|-------|-------|-------------|----------------------|------------------------|------------------|
| K6-01 | `cisco_its_security` | `cisco:cybervision:syslog`, `cisco:ise:syslog` | 90d hot | 2–8 GB/day | [GAP: customer archive] |
| K6-02 | `cisco_its_network` | `cisco:iosxe:syslog` | 90d hot | 1–4 GB/day | [GAP: customer archive] |

---

## 8. Section F1 — Field Inventory (COMPLETE)

### 8.1 `cisco:cybervision:syslog` — Fields

| Field name | Type | Description / provenance | Example | Notes |
|------------|------|-------------------------|---------|------|
| `_time` | time | Splunk event time | `2026-05-11T17:03:37.670Z` | Normalized from embedded ISO timestamp + syslog |
| `host` | string | Syslog host / reported host | `10.100.114.6` | May equal Cyber Vision Center IP |
| `source` | string | Ingest source | udp:516 or HEC source | [GAP: collector literal] |
| `sourcetype` | string | Splunk sourcetype | `cisco:cybervision:syslog` | Fixed at ingest |
| `index` | string | Target index | `cisco_its_security` | Routing via transforms/inputs |
| `cef_version` | string | CEF version | `0` | Header token after `CEF:` |
| `device_vendor` | string | CEF Device Vendor | `Cisco` | |
| `device_product` | string | CEF Device Product | `Cyber Vision` | |
| `device_version` | string | CEF Device Version | `1.0` | |
| `event_class_id` | string | CEF Signature ID | `port_scan`, `component_new` | Use for stable alert logic |
| `event_name` | string | CEF Name / human-readable event title | `Port scan detection[3]` | Phase 2: `EVAL-event_name = coalesce(name, event_name)` if TA maps CEF Name to `name` |
| `severity` | string | CEF Severity | `3` / `2` | Map per discovery Section D |
| `msg` | string | Human-readable extension | `Port scan detected by 192.168.205.4 on 192.168.205.3` | |
| `cat` | string | Category | `Security Events`, `Inventory Events` | |
| `SCVEventtype` | string | Cyber Vision event taxonomy | `port_scan` | Mirrors many `event_class_id` values |
| `SCVComponentId` | string | Component GUID | `594b11ab-34b0-57ef-a517-5f7c66774fd` | Inventory events |
| `SCVComponentName` | string | Component friendly name | `Unnamed component` | |
| `SCVSensorId` | string | Sensor GUID | `b738f1a5-7b60-4da8-a34e-3e0461e3d4e3` | |
| `center-id` | string | Cyber Vision Center UUID | `423cee82-...` | Quoted in raw event |
| `cmp-a` | string | Comparator A IP | `192.168.205.4` | Port scan scenario |
| `cmp-b` | string | Comparator B IP | `192.168.205.3` | Often OT victim asset |
| `cmp-a-mac` | string | Comparator A MAC | `dc:a6:32:c0:82:af` | |
| `cmp-b-mac` | string | Comparator B MAC | `00:04:81:00:aa:8a` | |
| `SCVPortScanDetailsProtocol` | string | Layer-4 protocol | `TCP` | Port scan only |
| `SCVPortScannerComponentId` | string | Scanner component id | `d1d94132-...` | Port scan only |
| `smac` | string | Source MAC | `00:14:22:01:13:00` | New component sample |

### 8.2 `cisco:iosxe:syslog` — Fields

| Field name | Type | Description / provenance | Example | Notes |
|------------|------|-------------------------|---------|------|
| `_time` | time | Event time | `2026-05-11T14:25:03Z` | |
| `host` | string | Device identity | `192.168.205.2` | Management address |
| `source` | string | Ingest path | syslog / hec | |
| `sourcetype` | string | Splunk sourcetype | `cisco:iosxe:syslog` | |
| `index` | string | Index | `cisco_its_network` | |
| `facility` | string | Syslog facility (derived) | `ENV` | Parsed from mnemonic |
| `severity_num` | string | Numeric severity | `3` | From `%ENV-3-...` |
| `mnemonic` | string | Mnemonic | `ALARM_INPUT_TRIGGERED` | |
| `module` | string | Module | `ENV` | Same as facility in IOS pattern |
| `alarm_input` | string | Alarm circuit id | `1/1` | Extract from message |
| `alarm_description` | string | Human label | `Cabinet Door` | |
| `interface` | string | Interface identifier | `Gi1/0/1` | **LINK** events (future) |
| `interface_state` | string | Link state | `up`, `down` | **LINK** events (future) |
| `config_user` | string | Configuring user | `admin` | **CONFIG** events (future) |

### 8.3 `cisco:ise:syslog` — Fields [Gap-Demo]

| Field name | Type | Description / provenance | Example | Notes |
|------------|------|-------------------------|---------|------|
| `_time` | time | Event time | `2026-05-11T10:00:00` | |
| `host` | string | Originating IP / hostname | `192.168.200.10` | |
| `source` | string | Ingest path | syslog / hec | |
| `sourcetype` | string | Splunk sourcetype | `cisco:ise:syslog` | Proposed |
| `event_id` | string | Record id | `0000000001` | From AI sample — validate |
| `event_name` | string | Logical name | `CISE_Failed_Attempts` | |
| `severity_label` | string | Textual severity | `NOTICE` | |
| `src_ip` | string | End-station IP | `192.168.205.4` | Sourced from `Device IP Address=` |
| `dest_ip` | string | ISE IP | `192.168.200.10` | From `DestinationIPAddress=` |
| `user` | string | Principal | `unknown` | From `UserName=` |
| `protocol` | string | AAA protocol | `Radius` | |
| `auth_method` | string | Method | `MSCHAPV2` | |
| `auth_protocol` | string | EAP type | `EAP-PEAP` | |
| `network_device_name` | string | NAD name | `IE3400_3AMV` | |
| `network_device_groups` | string | SGT / NDG path | `Device Type#All Device Types#Switches` | |
| `failure_reason` | string | Verbose reason | `24408 User authentication...` | |

---

## 9. Validation Hooks (Phase 2 entry criteria)

1. All dashboard SPL references ONLY indexes **`cisco_its_security`** and **`cisco_its_network`** (via macros or literals).  
2. No `| makeresults` in production dashboards or alerting searches.  
3. Pipe-per-line formatting validated by `methodology/tools/validate-app.py` (`check_spl_pipe_per_line`).  
4. Risk macro default (`15m`) matches business narrative; change control required to alter in production tenants.  

---

*End of FSD — Completed Inputs v1.0 (`fsd-completed.md`)*
