# AppInspect Checklist — cisco_its_demo v1.0.0

**Package:** `cisco_its_demo-1.0.0.tar.gz`
**Date:** 2026-05-12
**Target:** Splunk Cloud (Splunk Cloud Vetting)

---

## Pre-Submission Checklist

### File Structure
- [x] Single top-level directory matching app ID (`cisco_its_demo/`)
- [x] `default/app.conf` with all 4 stanzas
- [x] `default/data/ui/nav/default.xml`
- [x] `default/data/ui/views/*.xml` (5 dashboards, all `.xml`)
- [x] `metadata/default.meta`
- [x] No `local/` directory
- [x] No `outputs.conf`

### File Quality
- [x] Zero macOS artifacts (`.DS_Store`, `._*`, `__MACOSX`) — verified via `grep -c '\._'` = 0
- [x] No `*.pyc` or `__pycache__/` directories
- [x] File permissions: 644 (files), 755 (directories)
- [x] All files are valid UTF-8

### app.conf
- [x] `[install]` stanza present
- [x] `[ui]` stanza present
- [x] `[launcher]` stanza with `version = 1.0.0` (Major.Minor.Revision format)
- [x] `[package]` stanza with `id = cisco_its_demo`
- [x] `label` does NOT start with "Splunk For"

### Splunk Cloud Vetting
- [x] `metadata/default.meta` uses `sc_admin` (not `admin`)
- [x] `inputs.conf` contains ONLY comments — no active `[http://]`, `[tcp://]`, `[udp://]` stanzas
- [x] No `outputs.conf`
- [x] No `local/` directory or `metadata/local.meta`

### Configuration Files
- [x] `props.conf` — no duplicate stanzas (3 stanzas, all unique)
- [x] `transforms.conf` — no `match_type = EXACT`
- [x] `savedsearches.conf` — no banned keys (enableSched, not is_scheduled; counttype, not alert_type; etc.)
- [x] `savedsearches.conf` — all alerts have `description` and `alert.suppress`

### Dashboards
- [x] All 5 dashboard files are `.xml` (not `.json`)
- [x] All parse as valid XML + valid JSON in CDATA section
- [x] No `| makeresults` in any dataSource query
- [x] No `viz.*` type prefix used
- [x] All layout items use `type: "block"`
- [x] All inputs in `globalInputs`, not `structure`
- [x] Theme colors match `default-dark` theme

---

## validate-app.py Result

```
Results: 34 passed, 0 failed, 0 warnings
```

**Status: READY FOR APPINSPECT SUBMISSION**

---

## Submission Instructions

1. Log in to [Splunk AppInspect](https://dev.splunk.com/enterprise/reference/appinspect)
2. Upload `cisco_its_demo-1.0.0.tar.gz`
3. Select "Splunk Cloud" vetting criteria
4. Submit and await results

Alternatively, run locally with Splunk AppInspect CLI:
```bash
splunk-appinspect inspect cisco_its_demo-1.0.0.tar.gz --mode=test --included-tags=cloud
```
