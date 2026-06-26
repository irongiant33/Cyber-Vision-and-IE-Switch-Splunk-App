# Field Extraction Queries — ITS Security Demo
## Phase 2 Validation Artifact V-03

**Date:** 2026-05-12
**Purpose:** SPL queries to validate that field extractions in props.conf are working correctly.

---

## Test 1: Verify CEF Header Extraction (Cyber Vision)

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| head 10
| table _time, host, event_class_id, event_name, cef_severity, device_vendor, device_product
```

**Expected:** All rows have `event_class_id`, `cef_severity` populated. `device_vendor=Cisco`, `device_product=Cyber Vision`.

---

## Test 2: Verify CVE Extension Fields (Port Scan)

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog" SCVEventtype=port_scan
| head 10
| table _time, SCVEventtype, cmp-a, cmp-b, cmp-a-mac, cmp-b-mac, SCVPortScanDetailsProtocol
```

**Expected:** All rows have `cmp-a`, `cmp-b`, `SCVPortScanDetailsProtocol` populated.

---

## Test 3: Verify CIM Field Aliases (Network Traffic)

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog" SCVEventtype=port_scan
| head 10
| table _time, src, dest, src_mac, dest_mac, signature, protocol
```

**Expected:** `src` and `dest` populated (aliased from `cmp-a`/`cmp-b`). `signature` populated (aliased from `SCVEventtype`).

---

## Test 4: Verify Severity EVAL (Cyber Vision)

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| stats count BY cef_severity, severity
| sort cef_severity
```

**Expected:** Mapping: 1-2=informational/low, 3-4=low/medium, 5-6=medium, 7-8=high, 9-10=critical.

---

## Test 5: Verify IOS-XE Header Extraction

```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog"
| head 20
| table _time, host, iosxe_facility, iosxe_severity, iosxe_mnemonic
```

**Expected:** `iosxe_mnemonic` values include ALARM_INPUT_TRIGGERED, UPDOWN, CONFIG_I, etc.

---

## Test 6: Verify Door Alarm Field Extraction

```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog" iosxe_mnemonic=ALARM_INPUT_TRIGGERED
| table _time, host, alarm_input, alarm_description, alarm_state
```

**Expected:** `alarm_input` (e.g., "1/1"), `alarm_description` (e.g., "Cabinet Door"), `alarm_state` ("triggered" or "cleared").

---

## Test 7: Verify device_locations Lookup Enrichment

```spl
(index=cisco_its_security OR index=cisco_its_network)
| dedup host
| lookup device_locations device_ip AS host OUTPUTNEW location_name, lat, lon, cabinet_zone
| table host, location_name, lat, lon, cabinet_zone
```

**Expected:** Rows for 10.100.114.6 and 192.168.205.2 show populated location fields.

---

## Test 8: Verify risk_weights Lookup

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| eval event_type=coalesce(SCVEventtype,"unknown")
| lookup risk_weights event_type OUTPUTNEW risk_base_score, risk_category
| stats count BY event_type, risk_base_score, risk_category
```

**Expected:** port_scan shows risk_base_score=90, new_component shows risk_base_score=70.

---

## Test 9: Verify Macro Expansion

```spl
`its_door_alarms`
| head 5
| table _time, host, iosxe_mnemonic
```

**Expected:** Results from `index=cisco_its_network sourcetype="cisco:iosxe:syslog"` where `iosxe_mnemonic=ALARM_INPUT_TRIGGERED`.

---

## Test 10: End-to-End Risk Correlation Query

```spl
(`its_door_alarms`)
| eval door_time=_time
| append [search `its_cv_security_events`]
| eval cv_time=if(sourcetype="cisco:cybervision:syslog",_time,null())
| stats min(door_time) AS door_time, min(cv_time) AS cv_time BY host
| eval time_delta=abs(cv_time-door_time)
| eval risk_score=if(time_delta<60,100,if(time_delta<300,80,if(time_delta<900,60,40)))
| where isnotnull(door_time) AND isnotnull(cv_time) AND time_delta<900
| table host, door_time, cv_time, time_delta, risk_score
```

**Expected:** Rows showing correlated events with calculated risk scores. If no results in current time window, extend to `-7d`.
