# Alert Logic Test Queries — ITS Security Demo
## Phase 2 Validation Artifact V-05

**Date:** 2026-05-12
**Purpose:** SPL queries to test each alert's logic independently before deployment.

---

## Alert 1: Cabinet Physical Breach Risk

### Test A — Find any door-open events

```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog" iosxe_mnemonic=ALARM_INPUT_TRIGGERED
| stats count BY host, _time
| head 10
```

### Test B — Find any CV security events

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
  (SCVEventtype=port_scan OR SCVEventtype=new_component OR cat="Security Events")
| stats count BY host, SCVEventtype, _time
| head 10
```

### Test C — Full correlation query (extend time range for testing)

```spl
earliest=-7d
(index=cisco_its_network sourcetype="cisco:iosxe:syslog" iosxe_mnemonic=ALARM_INPUT_TRIGGERED)
OR (index=cisco_its_security sourcetype="cisco:cybervision:syslog"
    (SCVEventtype=port_scan OR SCVEventtype=new_component OR cat="Security Events"))
| eval log_type=if(sourcetype="cisco:iosxe:syslog","door_open","cv_security")
| eval door_time=if(log_type="door_open",_time,null())
| eval cv_time=if(log_type="cv_security",_time,null())
| eval cv_event=if(log_type="cv_security",coalesce(SCVEventtype,"security"),null())
| stats min(door_time) AS door_time, min(cv_time) AS cv_time, values(cv_event) AS cv_events BY host
| eval time_delta=abs(cv_time-door_time)
| eval risk_score=if(time_delta<60,100,if(time_delta<300,80,if(time_delta<900,60,40)))
| where isnotnull(door_time) AND isnotnull(cv_time) AND time_delta<900
| table host, door_time, cv_time, time_delta, risk_score, cv_events
| sort -risk_score
```

**Expected result:** At least 1 row showing correlated events given the live data in the demo lab.

---

## Alert 2: New OT Device Detected

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog" SCVEventtype=new_component
| eval device_name=coalesce(SCVComponentName,"Unknown")
| stats count BY host, device_name, SCVComponentId, msg
| where count > 0
```

**Expected result:** Row for the Dell device (192.168.197.21) seen in screenshot.

---

## Alert 3: Port Scan in OT Network

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog" SCVEventtype=port_scan
| stats count AS scan_count, values(SCVPortScanDetailsProtocol) AS protocols
        BY 'cmp-a', 'cmp-b'
| where scan_count > 0
| sort -scan_count
```

**Expected result:** Row for 192.168.205.4 scanning 192.168.205.3 with TCP.

---

## Alert 4: High Risk Correlation Score

```spl
earliest=-7d
(`its_door_alarms`)
| eval door_time=_time
| append [search `its_cv_security_events`]
| eval cv_time=if(sourcetype="cisco:cybervision:syslog",_time,null())
| eval cv_event=if(sourcetype="cisco:cybervision:syslog",SCVEventtype,null())
| stats min(door_time) AS door_time, min(cv_time) AS cv_time, values(cv_event) AS cv_events BY host
| eval time_delta=abs(cv_time-door_time)
| eval risk_score=if(time_delta<60,100,if(time_delta<300,80,if(time_delta<900,60,40)))
| where risk_score >= 80 AND time_delta < 300
| table host, door_time, cv_time, time_delta, risk_score, cv_events
```

**Expected result:** Rows with risk_score=80 or 100 where events are within 5 minutes.

---

## Alert Key Validation

```spl
| rest /servicesNS/-/cisco_its_demo/saved/searches
| search title IN ("Cabinet Physical Breach Risk","New OT Device Detected","Port Scan in OT Network","High Risk Correlation Score")
| table title, enableSched, counttype, relation, quantity, cron_schedule
```

**Expected:** 4 rows, `enableSched=1`, `counttype=number of events`, `relation=greater than`, `quantity=0`.
