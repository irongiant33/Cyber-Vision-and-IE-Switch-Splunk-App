# Live Data Discrepancy Report — Phase 2.5
## ITS America Security Demo / cisco_its_demo

**Date:** 2026-05-12
**Status:** Pre-validation (lab not yet connected)

---

## Status

This report is pre-populated with known expected discrepancies based on Phase 1 discovery. It will be updated during live data validation.

---

## Pre-Known Discrepancies

| ID | Description | Severity | Resolution |
|---|---|---|---|
| D-01 | cisco:ise:syslog events not available (lab has no ISE) | Low | Simulator provides test events |
| D-02 | device_locations.csv uses proxy coordinates | Low | Update with actual lat/lon before production |
| D-03 | IE3400 may emit additional mnemonic variants | Medium | Monitor and add EXTRACT rules if needed |

---

## Validation Not Yet Run

This report will be updated after the Phase 2.5 live data validation session with the customer lab.
