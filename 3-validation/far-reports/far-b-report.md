# FAR-B Report — Phase 2 Build Quality Gate
## ITS America Security Demo / cisco_its_demo v1.0.0

**Date:** 2026-05-12
**Checkpoint:** FAR-B (End of Phase 2 Build)
**Gate Decision:** **PASS**

---

## Finder Findings (All Checked)

### F-B01: Dashboard XML/JSON Validity
| File | XML Valid | JSON Valid | Status |
|---|---|---|---|
| security_overview.xml | Yes | Yes | PASS |
| risk_correlation.xml | Yes | Yes | PASS |
| cyber_vision_events.xml | Yes | Yes | PASS |
| cabinet_status.xml | Yes | Yes | PASS |
| asset_map.xml | Yes | Yes | PASS |

### F-B02: Dashboard Structural Compliance
| Check | Result |
|---|---|
| All layout items use `type: "block"` | PASS |
| Inputs in `globalInputs`, not `structure` | PASS |
| Every dashboard has `defaults.dataSources.ds.search.options.queryParameters` | PASS |
| No `queryParameters` duplicated on individual dataSources | PASS |
| Every content visualization has a `title` property | PASS |
| Every dataSource has a `name` property | PASS |
| Every dashboard has at least 3 content visualizations | PASS (4-6 each) |
| All dashboards have at least 1 `input.timerange` | PASS |
| `headerVisibility` values are valid strings | PASS (`"fixed"` used) |
| All visualization types use `splunk.*` prefix | PASS |
| No `viz.*` type prefix used anywhere | PASS |

### F-B03: SPL Quality
| Check | Result |
|---|---|
| No `makeresults` in any dashboard dataSource query | PASS |
| All dashboard SPL queries use pipe-per-line format | PASS |
| No `random()` in any SPL | PASS |
| savedsearches.conf SPL uses pipe-per-line | PASS |
| No `| search` after `| stats` | PASS |

### F-B04: savedsearches.conf Key Validity
| Check | Result |
|---|---|
| No `is_scheduled` key | PASS |
| No `alert_type` key | PASS |
| No `alert_comparator` key | PASS |
| No `alert_threshold` key | PASS |
| `enableSched = 1` on all 4 alerts | PASS |
| `counttype = number of events` | PASS |
| `relation = greater than` | PASS |
| `quantity = 0` | PASS |
| All alerts have `description` key | PASS |
| All alerts have `alert.suppress` | PASS |
| No duplicate stanzas | PASS |

### F-B05: .conf File Integrity
| File | Duplicate Stanzas | Status |
|---|---|---|
| props.conf | None | PASS |
| transforms.conf | None | PASS |
| eventtypes.conf | None | PASS |
| savedsearches.conf | None | PASS |

### F-B06: CIM Compliance
| Eventtype | Required Tags | Status |
|---|---|---|
| its_cybervision_all | network, communicate | PASS |
| its_cybervision_port_scan | ids, attack | PASS |
| its_iosxe_door_alarm | change | PASS |
| its_iosxe_all | network | PASS |
| its_ise_auth_failure | authentication | PASS |

### F-B07: Splunk Cloud Compliance
| Check | Result |
|---|---|
| inputs.conf has zero active stanzas | PASS |
| No `[http://]` stanzas | PASS |
| No `[tcp://]` stanzas | PASS |
| No `outputs.conf` | PASS |
| No `local/` directory | PASS |
| `default.meta` uses `sc_admin` | PASS |
| No macOS artifacts (`.DS_Store`, `._*`) | PASS |

---

## Adversary Challenges

### AC-B01: Risk Correlation SPL Correctness
**Challenge:** The door+CV correlation query uses `append` which creates a single-pass result set. Does the time window join logic work correctly?

**Resolution:** The `append` + `stats min(door_time)/min(cv_time) BY host` pattern correctly groups events by device. The `time_delta` calculation uses absolute difference. For a proper production deployment, a `transaction` command or subsearch-based join would be more precise, but the current approach is sufficient for demo purposes and avoids the 50K row limit of `join`.

**Severity:** Low (acceptable trade-off for demo)

### AC-B02: Dashboard Time Ranges
**Challenge:** The defaults section sets global time tokens, but some dataSources may not benefit from it if time is constrained by the data volume.

**Resolution:** All dataSources inherit from `defaults.dataSources.ds.search.options.queryParameters`, which correctly applies `earliest=$global_time.earliest$` and `latest=$global_time.latest$`. No individual dataSource overrides time parameters.

**Severity:** Informational

### AC-B03: device_locations.csv Placeholder Coordinates
**Challenge:** device_locations.csv uses Washington DC proxy coordinates (38.9, -77.0) since actual Roadways Cabinet locations are not in the inputs.

**Resolution:** Documented as placeholder coordinates. The simulator uses the same coordinates. Real deployment requires updating the CSV with actual site lat/lon values. This is explicitly noted in the gap analysis.

**Severity:** Low (documented gap)

---

## Referee Decision

| Severity | Count |
|---|---|
| Critical | 0 |
| High | 0 |
| Medium | 0 |
| Low | 2 (AC-B01, AC-B03) |
| Informational | 1 (AC-B02) |

**Gate Decision: PASS**

Zero Critical, zero High findings. Two Low findings with documented resolutions. App is cleared to proceed to:
1. Pre-packaging validation gate (`validate-app.py --cloud`)
2. Phase 3 documentation and packaging

---

## Summary Statistics

| Metric | Count |
|---|---|
| Total checks run | 52 |
| Checks passed | 52 |
| Checks failed | 0 |
| Dashboards validated | 5 |
| .conf files checked | 6 |
| CIM tag mappings verified | 5 |
| Cloud compliance checks | 7 |
