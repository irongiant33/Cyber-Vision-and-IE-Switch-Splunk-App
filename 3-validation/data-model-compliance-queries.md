# Data Model Compliance Queries — ITS Security Demo
## Phase 2 Validation Artifact V-04

**Date:** 2026-05-12
**Purpose:** SPL queries to validate CIM data model compliance.

---

## Network Traffic Data Model

### Required fields: src, dest, protocol, vendor_product

```spl
| tstats count FROM datamodel=Network_Traffic.All_Traffic
  WHERE index=cisco_its_security sourcetype="cisco:cybervision:syslog"
  BY All_Traffic.src, All_Traffic.dest, All_Traffic.protocol, All_Traffic.vendor_product
| head 20
```

**Expected:** Results populated with CV events. If empty, check tags (network, communicate) on `its_cybervision_all` eventtype.

---

## Intrusion Detection Data Model

### Required fields: ids_type, signature, src, dest

```spl
| tstats count FROM datamodel=Intrusion_Detection.IDS_Attacks
  WHERE index=cisco_its_security sourcetype="cisco:cybervision:syslog"
  BY IDS_Attacks.ids_type, IDS_Attacks.signature, IDS_Attacks.src, IDS_Attacks.dest
| head 20
```

**Expected:** port_scan events appear with `signature=port_scan`, `ids_type=port_scan`. If empty, check tags (ids, attack) on `its_cybervision_port_scan` eventtype.

---

## Change Data Model

### Required fields: action, user (or host)

```spl
| tstats count FROM datamodel=Change.All_Changes
  WHERE index=cisco_its_network sourcetype="cisco:iosxe:syslog"
  BY All_Changes.action, All_Changes.host
| head 20
```

**Expected:** Door alarm events appear with `action=alarm_triggered`. If empty, check tags (change) on `its_iosxe_door_alarm` eventtype.

---

## Authentication Data Model [Gap-Demo]

### Required fields: action, user, src, dest

```spl
| tstats count FROM datamodel=Authentication.Authentication
  WHERE index=cisco_its_security sourcetype="cisco:ise:syslog"
  BY Authentication.action, Authentication.user, Authentication.src
| head 20
```

**Expected:** ISE auth events when available. Gap-Demo data from simulator will test this path.

---

## Tag Verification Queries

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| head 5
| eval has_network_tag=if(tag="network","yes","no")
| eval has_communicate_tag=if(tag="communicate","yes","no")
| eval has_ids_tag=if(tag="ids","yes","no")
| table host, has_network_tag, has_communicate_tag, has_ids_tag
```

```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog" iosxe_mnemonic=ALARM_INPUT_TRIGGERED
| head 5
| eval has_change_tag=if(tag="change","yes","no")
| table host, has_change_tag
```
