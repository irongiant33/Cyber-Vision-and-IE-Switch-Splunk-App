# VISTA Build Checklist — ITS America Security Demo
## App ID: cisco_its_demo | Version: 1.0.0 | Date: 2026-05-12

> **RULE P02:** This file was created BEFORE any `.conf` file was written.
> Update each row as deliverables are completed. Progress tracked per phase.

---

## Progress Summary

| Phase | Total | Complete | In Progress | Pending |
|-------|-------|----------|-------------|---------|
| Phase 0 — Enrichment | 2 | 2 | 0 | 0 |
| Phase 1 — Discovery | 4 | 0 | 0 | 4 |
| Phase 2 — App Build | 17 | 0 | 0 | 17 |
| Phase 2 — Validation | 9 | 0 | 0 | 9 |
| Phase 3 — Docs | 10 | 0 | 0 | 10 |
| Phase 3 — Simulator | 8 | 0 | 0 | 8 |
| Phase 3 — Packaging | 2 | 0 | 0 | 2 |
| **TOTAL** | **52** | **2** | **0** | **50** |

---

## Phase 0 — Input Enrichment

| # | File | Status | Notes |
|---|------|--------|-------|
| P0-01 | `outputs/0-enrichment/fsd-inputs-enriched.md` | ✅ COMPLETE | 5 images analyzed, assets + fields extracted |
| P0-02 | `outputs/0-enrichment/research-log.md` | ✅ COMPLETE | R001–R005 research entries |

---

## Phase 1 — Discover & Design

| # | File | Status | Notes |
|---|------|--------|-------|
| P1-01 | `outputs/1-discovery/discovery-report.md` | ⬜ PENDING | Sections A–M, K1–K6, 3x sample events |
| P1-02 | `outputs/1-discovery/fsd-completed.md` | ⬜ PENDING | K-tables, field inventory F1 |
| P1-03 | `outputs/1-discovery/solution-brief.md` | ⬜ PENDING | Non-technical customer doc |
| P1-04 | `outputs/1-discovery/use-case-pipeline-map.md` | ⬜ PENDING | Lane matrix: ask→pipeline→outcome |

---

## Phase 2 — Splunk App (`outputs/2-app/cisco_its_demo/`)

### Configuration Files

| # | File | Status | Notes |
|---|------|--------|-------|
| A-01 | `default/app.conf` | ⬜ PENDING | 4 stanzas: [install][ui][launcher][package] |
| A-02 | `default/inputs.conf` | ⬜ PENDING | Cloud: comments only, no active stanzas |
| A-03 | `default/props.conf` | ⬜ PENDING | Great 8 × 3 sourcetypes, single stanza each |
| A-04 | `default/transforms.conf` | ⬜ PENDING | Lookups + field extractions |
| A-05 | `default/eventtypes.conf` | ⬜ PENDING | 6 eventtypes for CV + IOS-XE events |
| A-06 | `default/tags.conf` | ⬜ PENDING | CIM data model tags |
| A-07 | `default/macros.conf` | ⬜ PENDING | `its_risk_window`, `its_cv_index`, `its_network_index` |
| A-08 | `default/savedsearches.conf` | ⬜ PENDING | 4 alerts, valid keys only |
| A-09 | `lookups/device_locations.csv` | ⬜ PENDING | 8+ devices with lat/lon |
| A-10 | `lookups/risk_weights.csv` | ⬜ PENDING | Event type risk scores |
| A-11 | `default/data/ui/nav/default.xml` | ⬜ PENDING | 5 dashboards in nav |
| A-12 | `metadata/default.meta` | ⬜ PENDING | sc_admin for Splunk Cloud |
| A-13 | `README/data-dictionary.md` | ⬜ PENDING | Field reference in app |

### Dashboards (Dashboard Studio .xml)

| # | File | Status | Panels | Notes |
|---|------|--------|--------|-------|
| D-01 | `default/data/ui/views/security_overview.xml` | ⬜ PENDING | ≥5 | KPIs + risk trend + live ticker |
| D-02 | `default/data/ui/views/risk_correlation.xml` | ⬜ PENDING | ≥5 | Headline: correlated events, tunable window |
| D-03 | `default/data/ui/views/asset_map.xml` | ⬜ PENDING | ≥3 | Geospatial cabinet/device map |
| D-04 | `default/data/ui/views/cyber_vision_events.xml` | ⬜ PENDING | ≥4 | CV event explorer |
| D-05 | `default/data/ui/views/cabinet_status.xml` | ⬜ PENDING | ≥4 | IE3400 door + network health |

### Dashboard Quality Gates (per dashboard)

| Gate | D-01 | D-02 | D-03 | D-04 | D-05 |
|------|------|------|------|------|------|
| Valid XML | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Valid JSON in CDATA | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Has `"title"` field | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Has `input.timerange` | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Has `defaults.queryParameters` | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| ≥3 content vizs | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| All items in layout have IDs | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Inputs in globalInputs only | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| No `makeresults` | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| SPL pipe-per-line | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Phase 2 — Validation (`outputs/3-validation/`)

| # | File | Status | Notes |
|---|------|--------|-------|
| V-01 | `field-registry.md` | ⬜ PENDING | All fields from F1 |
| V-02 | `index-routing-table.md` | ⬜ PENDING | sourcetype → index mapping |
| V-03 | `field-extraction-queries.md` | ⬜ PENDING | SPL to validate field extractions |
| V-04 | `data-model-compliance-queries.md` | ⬜ PENDING | CIM DM validation queries |
| V-05 | `alert-logic-test-queries.md` | ⬜ PENDING | Test SPL for each alert |
| V-06 | `expected-data-formats.md` | ⬜ PENDING | Sample events per sourcetype |
| V-07 | `validation-report.md` | ⬜ PENDING | Gate summary |
| V-08 | `far-reports/far-r-report.md` | ⬜ PENDING | Phase 1 FAR review |
| V-09 | `far-reports/far-b-report.md` | ⬜ PENDING | Phase 2 FAR review |

### Configuration Validation Gates

| Gate | Status | Notes |
|------|--------|-------|
| props.conf: no duplicate stanzas | ⬜ | `grep '^\[' props.conf \| sort \| uniq -d` returns empty |
| props.conf: single stanza per sourcetype | ⬜ | Manually verified |
| savedsearches.conf: no banned keys | ⬜ | `grep -n '^is_scheduled\|^alert_type\|...'` returns empty |
| savedsearches.conf: no orphaned pipe lines | ⬜ | `grep -n '^\| '` returns empty |
| transforms.conf: all CSV files present | ⬜ | device_locations.csv, risk_weights.csv |
| inputs.conf: Cloud compliant (comments only) | ⬜ | No active [http://] [tcp://] [udp://] stanzas |
| default.meta: uses sc_admin | ⬜ | No 'admin' without 'sc_' prefix |

---

## Phase 3 — Documentation (`outputs/4-documentation/`)

| # | File | Status | K-table items covered |
|---|------|--------|-----------------------|
| Doc-01 | `solution-overview.md` | ⬜ PENDING | All K1/K2/K3 |
| Doc-02 | `data-dictionary.md` | ⬜ PENDING | All K1 sourcetypes + fields |
| Doc-03 | `user-guide.md` | ⬜ PENDING | All K2 dashboards, all K3 alerts |
| Doc-04 | `administrator-guide.md` | ⬜ PENDING | All indexes, HEC tokens, RBAC |
| Doc-05 | `integration-guide.md` | ⬜ PENDING | All K1 data sources + connection details |
| Doc-06 | `operations-guide.md` | ⬜ PENDING | All domains, all K3 alert triage |
| Doc-07 | `deployment-runbook.md` | ⬜ PENDING | Step-by-step with verification |
| Doc-08 | `gap-analysis.md` | ⬜ PENDING | ISE [AI-SUGGESTED] + other gaps |
| Doc-09 | `implementer-value-report.md` | ⬜ PENDING | VISTA ROI |
| Doc-10 | `customer-value-assessment.md` | ⬜ PENDING | Business value |

---

## Phase 3 — Simulator (`outputs/6-simulator/`)

| # | File | Status | Notes |
|---|------|--------|-------|
| S-01 | `README.md` | ⬜ PENDING | Setup + usage |
| S-02 | `simulate.py` | ⬜ PENDING | Main orchestrator |
| S-03 | `config.yaml` | ⬜ PENDING | HEC endpoint, index config |
| S-04 | `requirements.txt` | ⬜ PENDING | Python deps |
| S-05 | `generators/cisco_cybervision_generator.py` | ⬜ PENDING | CV CEF event generator |
| S-06 | `generators/cisco_iosxe_generator.py` | ⬜ PENDING | IOS-XE syslog generator |
| S-07 | `generators/cisco_ise_generator.py` | ⬜ PENDING | ISE syslog generator |
| S-08 | `scenarios/normal_operations.yaml` | ⬜ PENDING | Baseline traffic |
| S-09 | `scenarios/warning_escalation.yaml` | ⬜ PENDING | Approaching threshold |
| S-10 | `scenarios/critical_event.yaml` | ⬜ PENDING | Door open + port scan |

---

## Phase 3 — Packaging (`outputs/5-packaging/`)

| # | File | Status | Notes |
|---|------|--------|-------|
| Pkg-01 | `appinspect-checklist.md` | ⬜ PENDING | Cloud vetting checklist |
| Pkg-02 | `cisco_its_demo-1.0.0.tar.gz` | ⬜ PENDING | COPYFILE_DISABLE=1, zero macOS artifacts |

---

## Data Lineage Summary

| Stage | Expected Fields | Actual Fields | Status |
|-------|----------------|---------------|--------|
| Phase 1 Field Inventory (F1) | TBD | — | ⬜ |
| Phase 2 Field Registry | TBD | — | ⬜ |
| Phase 3 Data Dictionary | TBD | — | ⬜ |
| Simulator generators | TBD | — | ⬜ |

---

## SPL Sourcetype Registry

| Sourcetype | Index | Props stanza | Eventtypes | Tags | Dashboards | Alerts |
|-----------|-------|--------------|------------|------|------------|--------|
| `cisco:cybervision:syslog` | `cisco_its_security` | ⬜ | ⬜ | ⬜ | D-01,D-02,D-04 | A-01,A-02,A-03 |
| `cisco:iosxe:syslog` | `cisco_its_network` | ⬜ | ⬜ | ⬜ | D-02,D-05 | A-01,A-04 |
| `cisco:ise:syslog` [Gap-Demo] | `cisco_its_security` | ⬜ | ⬜ | ⬜ | D-01 | — |

---

*Last updated: 2026-05-12 — CHECKLIST.md created BEFORE any .conf file per P02*
