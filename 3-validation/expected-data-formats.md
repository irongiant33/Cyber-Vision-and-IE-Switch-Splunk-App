# Expected Data Formats — ITS Security Demo
## Phase 2 Validation Artifact V-06

**Date:** 2026-05-12
**Source:** Live Splunk screenshots from ITS America demo lab

---

## cisco:cybervision:syslog — Port Scan Event

**Raw event (confirmed from SplunkSPL_CV_PortScan.png):**
```
May 11 13:04:35 10.100.114.6 2026-05-11T17:03:37.670530+00:00 Center cybervision[1]: CEF:0|Cisco|Cyber Vision|1.0|port_scan|Port scan detection[3]|cat=Security Events msg=Port scan detected by 192.168.205.4 on 192.168.205.3 cmp-a-mac=dc:a6:32:c0:82:af cmp-b-mac=00:04:81:00:aa:8a cmp-a=192.168.205.4 cmp-b=192.168.205.3 SCVEventtype=port_scan SCVPortScanDetailsProtocol=TCP SCVPortScannerComponentId=d1d94132-f775-5b10-9b49-4d240db0193d center-id="423cee82-cf24-280b-5fb1-343905072739"
```

**Expected extracted fields:**
```
event_class_id = port_scan
cef_severity = 3
cat = Security Events
msg = Port scan detected by 192.168.205.4 on 192.168.205.3
cmp-a = 192.168.205.4
cmp-b = 192.168.205.3
cmp-a-mac = dc:a6:32:c0:82:af
cmp-b-mac = 00:04:81:00:aa:8a
SCVEventtype = port_scan
SCVPortScanDetailsProtocol = TCP
SCVPortScannerComponentId = d1d94132-f775-5b10-9b49-4d240db0193d
center-id = 423cee82-cf24-280b-5fb1-343905072739
src = 192.168.205.4   (CIM alias from cmp-a)
dest = 192.168.205.3  (CIM alias from cmp-b)
signature = port_scan (CIM alias from SCVEventtype)
severity = low        (cef_severity=3 → low)
vendor_product = Cisco Cyber Vision
```

---

## cisco:cybervision:syslog — New Component Event

**Raw event (confirmed from SplunkSPL_CV_NewComponentDetectedAlert.png):**
```
May 12 00:59:25 10.100.114.6 2026-05-12T05:00:02.538001+00:00 Center cybervision[1]: CEF:0|Cisco|Cyber Vision|1.0|component_new|New component detected[2]|cat=Inventory Events msg=New component detected on the network: IP 192.168.197.21, MAC 00:14:22:01:13:00 smac=00:14:22:01:13:00 SCVComponentId=594b11ab-34b0-57ef-a517-5f7c66774fd SCVComponentName=Unnamed component SCVSensorId=b738f1a5-7b60-4da8-a34e-3e0461e3d4e3 center-id="442cd5dc-2d8d-3e11-053a-fccd56314014"
```

**Expected extracted fields:**
```
event_class_id = component_new
cef_severity = 2
cat = Inventory Events
msg = New component detected on the network: IP 192.168.197.21, MAC 00:14:22:01:13:00
smac = 00:14:22:01:13:00
SCVComponentId = 594b11ab-34b0-57ef-a517-5f7c66774fd
SCVComponentName = Unnamed component
SCVSensorId = b738f1a5-7b60-4da8-a34e-3e0461e3d4e3
center-id = 442cd5dc-2d8d-3e11-053a-fccd56314014
SCVEventtype = new_component
severity = low  (cef_severity=2 → low)
vendor_product = Cisco Cyber Vision
```

---

## cisco:iosxe:syslog — Door Open Alarm Event

**Raw event (confirmed format from IOS-XE documentation + screenshot context):**
```
<131>May 11 14:25:03 192.168.205.2 2026-05-11: %ENV-3-ALARM_INPUT_TRIGGERED: Alarm input 1/1 Cabinet Door is triggered
```

**Expected extracted fields:**
```
host = 192.168.205.2
iosxe_facility = ENV
iosxe_severity = 3
iosxe_mnemonic = ALARM_INPUT_TRIGGERED
alarm_input = 1/1
alarm_description = Cabinet Door
alarm_state = triggered
severity = high  (iosxe_severity=3 → high)
action = alarm_triggered
vendor_product = Cisco IOS-XE
```

---

## cisco:ise:syslog — Auth Failure [AI-SUGGESTED, Gap-Demo]

**Synthetic sample event (from research):**
```
May 11 10:00:00 192.168.200.10 CISE_Failed_Attempts 0000000001 1 0 2026-05-11 10:00:00.123 +00:00 0000000001 5400 NOTICE Failed-Authentication: Authentication failed, ConfigVersionId=100, Device IP Address=192.168.205.4, DestinationIPAddress=192.168.200.10, DestinationPort=1812, UserName=unknown, Protocol=Radius, RequestLatency=1, NetworkDeviceName=IE3400_3AMV, AuthenticationMethod=MSCHAPV2, AuthenticationProtocol=EAP-PEAP, SelectedAccessService=Default Network Access, SelectedAuthorizationProfiles=DenyAccess, FailureReason=24408 User authentication against Active Directory failed
```

**Expected extracted fields:**
```
ise_log_category = CISE_Failed_Attempts
event_id = 5400
ise_severity_label = NOTICE
ise_event_type = Failed-Authentication
Device_IP_Address = 192.168.205.4
src = 192.168.205.4       (CIM alias)
dest = 192.168.200.10     (CIM alias from DestinationIPAddress)
dest_port = 1812          (CIM alias)
user = unknown            (CIM alias from UserName)
dvc = IE3400_3AMV         (CIM alias from NetworkDeviceName)
action = failure          (EVAL from ise_event_type)
vendor_product = Cisco ISE
```
