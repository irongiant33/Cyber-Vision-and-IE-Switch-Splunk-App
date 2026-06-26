# Live Data Validation Guide — Phase 2.5
## ITS America Security Demo / cisco_its_demo

**Date:** 2026-05-12
**Purpose:** Step-by-step guide for validating the app against live data from the Cisco demo lab.

---

## Prerequisites

- Splunk Cloud instance with cisco_its_demo app installed
- Cisco Cyber Vision (10.100.114.6) sending syslog to Splunk HEC
- Cisco IE3400 (192.168.205.2) sending IOS-XE syslog to Splunk HEC
- HEC tokens configured per integration-guide.md
- Indexes `cisco_its_security` and `cisco_its_network` created

---

## Step 1: Verify Data Ingestion

```spl
index=cisco_its_security OR index=cisco_its_network
| stats count BY index, sourcetype, host
| sort -count
```

**Pass criteria:** At least 1 row per sourcetype per expected host.

---

## Step 2: Verify Field Extraction — Cyber Vision

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| head 5
| table _time, host, SCVEventtype, cmp-a, cmp-b, cef_severity, device_vendor
```

**Pass criteria:** All fields populated, `device_vendor=Cisco`.

---

## Step 3: Trigger a Test Door Open

1. Open the IE3400 cabinet door in the demo lab
2. Wait 30 seconds
3. Run the following search:

```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog" iosxe_mnemonic=ALARM_INPUT_TRIGGERED
| head 5
| table _time, host, alarm_input, alarm_description, alarm_state
```

**Pass criteria:** 1+ rows showing `alarm_state=triggered`.

---

## Step 4: Verify Risk Correlation Dashboard

1. Navigate to the Risk Correlation dashboard
2. Set time range to Last 15 Minutes
3. Verify the "Correlated Incidents" KPI shows a non-zero value
4. Check the correlated events table for the door-open event

**Pass criteria:** At least 1 correlated event shown when door was opened.

---

## Step 5: Test Tunable Risk Window

1. On the Risk Correlation dashboard, change "Risk Window" dropdown to 5m
2. Verify table updates to show fewer results
3. Change to 30m and verify more results appear

**Pass criteria:** Result count changes proportionally with window size.
