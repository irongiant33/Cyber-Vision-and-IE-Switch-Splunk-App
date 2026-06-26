# Splunk VISTA — Enriched FSD Inputs
## ITS America Security Demo — Phase 0 Output

**Prepared by:** VISTA AI (Phase 0 Input Enrichment)
**Date:** 2026-05-12
**Research Mode:** Art of the Possible
**Source Materials Analyzed:** 5 images (network diagrams + Splunk SPL screenshots)

---

## Section 0 Enrichment — Source Material Analysis

### Source 1: IE3400NetDiagram.png

**Extracted facts:**
- Switch model: Cisco IE3400 (labeled `IE3400_3AMV`)
- Management port: g1/3 — access VLAN 10
- VLAN 10 SVI: 192.168.205.130/25
- Admin credentials (demo only): admin / C1sco123!!
- ERSPAN mirror session configured:
  - `monitor session 1 source interface g1/4 - 8 rx`
  - `monitor session 1 destination remote vlan 2508`
  - `monitor session 1 destination format-erspan 169.254.1.2`
- Cyber Vision Sensor + SEA: 192.168.205.222, Capture IP 169.254.1.2, Capture VLAN 2508
- Connected OT devices on g1/6: Econolite Cobalt traffic controller (IP unknown at diagram time)
- Connected device on g1/7: Axis P3935-LR or MV53X IP camera (IP unknown at diagram time)

**Inferred data flows:**
- IE3400 mirrors traffic from ports g1/4 through g1/8 (rx) to Cyber Vision via ERSPAN
- IE3400 generates IOS-XE syslog including door contact closure alarm: `%ENV-3-ALARM_INPUT_TRIGGERED`
- Cyber Vision passively inspects all mirrored traffic and generates security events

---

### Source 2: RoadwaysCabinetNetDiagram.png

**Extracted facts (Roadways Cabinet topology):**
- IE3400 switch: VLAN 10 SVI 192.168.205.130/25
- Cyber Vision Sensor: 192.168.205.222
- Raspberry Pi: MAC dc:a6:32:c0:82:af (appears in CV asset inventory)
- Econolite Cobalt: 192.168.205.3 (traffic signal controller)
- Jetson Nano (NVIDIA): 192.168.205.130, credentials jetson / 1jetsonNANO!
- Daktronics DMS Controller VFC-3000: 192.168.205.150 (Dynamic Message Sign)
- IR1101 router connects cabinet to upstream network (from topology context)

**Cabinet physical security context:**
- The IE3400 has a physical door contact sensor (Alarm Input 1/2)
- `%ENV-3-ALARM_INPUT_TRIGGERED: Alarm input [1/2] [Description] is triggered` = cabinet door opened
- This is the primary physical security trigger for the demo correlation use case

**Cyber Vision map (from RoadwaysCabinetNetDiagram context):**
- Roadways_Cabinet group visible in CV UI containing: raspberrypi, Econolite Cobalt, IE3400 (VLAN 10 SVI), IR1101, Jetson Nano
- CV tags on Econolite: Insecure, Port Scan Activity, Authentication, Database, Email, Host Config, IT File Sync, Log, Net Management, Net Routing (+23 more)

---

### Source 3: SplunkSPL_CV_NewComponentDetectedAlert.png

**SPL query observed:**
```spl
index=_x sourcetype="cisco:cybervision:syslog" host IN (*) severity IN (*) * event_class_id=*
| message="New component detected on the network: IP 192.168.197.21, 00:14:22:01:13:00, vendor Dell"
```

**Sample event extracted (2026-05-12 00:59:25):**
```
May 12 00:59:25 10.100.114.6 2026-05-12T05:00:02.538001+00:00 Center cybervision[1]: CEF:0|Cisco|Cyber Vision|1.0|component_new|New component detected[2]|cat=Inventory Events msg=New component detected on the network: IP 192.168.197.21, MAC 00:14:22:01:13:00 smac=00:14:22:01:13:00 SDVComponentId=594b11ab-34b0-57ef-a517-5f7c66774fd SCVComponentName=Unnamed component SCVSensorId=b738f1a5-7b60-4da8-a34e-3e0461e3d4e3 center-id="442cd5dc-2d8d-3e11-053a-fccd56314014"
```

**Confirmed fields:**
- `sourcetype`: `cisco:cybervision:syslog`
- `host`: `10.100.114.6` (Cyber Vision center IP)
- `source`: `udp:516`
- `_time`: ISO 8601 timestamp embedded in event
- CEF header fields: DeviceVendor=Cisco, DeviceProduct=Cyber Vision, DeviceVersion=1.0
- `event_class_id`: `component_new`
- `severity`: (numeric, from CEF header)
- `msg` / `message`: human-readable description
- `SCVEventtype`: `new_component`
- `SCVComponentId`: UUID
- `SCVComponentName`: device name
- `SCVSensorId`: UUID of sensor that detected it
- `center-id`: UUID of CV center
- `smac`: source MAC address
- IP and MAC embedded in message field

---

### Source 4: SplunkSPL_CV_PortScan.png

**SPL query observed:**
```spl
index=_x sourcetype="cisco:cybervision:syslog" host IN (*) severity IN (*) * event_class_id=*
| message="Port scan detected by 192.168.205.4 on 192.168.205.3"
```

**Sample event extracted (2026-05-11 13:04:35):**
```
May 11 13:04:35 10.100.114.6 2026-05-11T17:03:37.670530+00:00 Center cybervision[1]: CEF:0|Cisco|Cyber Vision|1.0|port_scan|Port scan detection[3]|cat=Security Events msg=Port scan detected by 192.168.205.4 on 192.168.205.3 cmp-a-mac=dc:a6:32:c0:82:af cmp-b-mac=00:04:81:00:aa:8a cmp-a=192.168.205.4 cmp-b=192.168.205.3 SCVEventtype=port_scan SCVPortScanDetailsProtocol=TCP SCVPortScannerComponentId=d1d94132-f775-5b10-9b49-4d240db019 3d SCVPortScannerComponentId=5fa09924-af57-5cca-b863-241e7fe868b7 center-id="423cee82-cf24-280b-5fb1-343905072739"
```

**Confirmed additional fields:**
- `event_class_id`: `port_scan`
- `SCVEventtype`: `port_scan`
- `SCVPortScanDetailsProtocol`: TCP
- `cmp-a`: source IP of scanner
- `cmp-b`: target IP being scanned
- `cmp-a-mac`, `cmp-b-mac`: MAC addresses of scanner/target
- `SCVPortScannerComponentId`: UUID of the scanning component in CV inventory
- Category: `Security Events`

---

### Source 5: SplunkSPL_DoorOpenAlert.png

**SPL query observed (the headline correlation search):**
```spl
(sourcetype="cisco:cybervision:syslog" host="10.100.114.6") OR
(sourcetype="cisco:iosxe:syslog" host="192.168.205.2")
| eval log_type = if(sourcetype="cisco:iosxe:syslog", "Door Open Alert", "Cyber Vision Alert")
| timechart span=5m count by log_type
```

**Result:** 248 events over 5/5/26 2:00PM to 5/12/26 2:44PM
- Both `cisco:cybervision:syslog` (from 10.100.114.6) and `cisco:iosxe:syslog` (from 192.168.205.2) are actively ingested
- Time correlation between door open events and CV security events is the demo's core value proposition
- Spike pattern visible: CV alerts spike at 3:45-4:00 PM on Fri May 8, 2026

**Confirmed IOS-XE sourcetype:**
- `sourcetype`: `cisco:iosxe:syslog`
- `host`: `192.168.205.2` (IE3400 management IP)
- Door open alarm message: `%ENV-3-ALARM_INPUT_TRIGGERED: Alarm input [1/2] [Description] is triggered`

---

## Enriched Asset Registry

| Asset | IP Address | MAC | Role | CV Group | data_class |
|-------|-----------|-----|------|----------|------------|
| Cyber Vision Center | 10.100.114.6 | — | Security analytics platform | — | Management |
| IE3400_3AMV | 192.168.205.2 | — | OT network switch + door sensor | Roadways_Cabinet | Infrastructure |
| Cisco Cyber Vision Sensor | 192.168.205.222 | — | Passive DPI sensor | Roadways_Cabinet | Security |
| IR1101 | (upstream) | — | Industrial router | Roadways_Cabinet | Infrastructure |
| Econolite Cobalt | 192.168.205.3 | 00:04:81:00:aa:8a | Traffic signal controller | Roadways_Cabinet | OT-Safety |
| Raspberry Pi | 192.168.205.4 | dc:a6:32:c0:82:af | Edge compute | Roadways_Cabinet | Edge |
| Jetson Nano | 192.168.205.130 | — | AI edge device | Roadways_Cabinet | Edge |
| Daktronics DMS VFC-3000 | 192.168.205.150 | — | Dynamic message sign | Roadways_Cabinet | OT |
| Axis P3935-LR / MV53X | (unknown) | — | IP camera | Roadways_Cabinet | Physical Security |

**[AI-SUGGESTED]** Additional assets observed in CV UI (RoadwaysCabinetNetDiagram):
- Multiple unnamed components in CV inventory pending identification
- CV shows "Failed to fetch precomputation" suggesting some analytics features need configuration

---

## Enriched Sourcetype List

| # | Sourcetype | Source | Transport | Status |
|---|-----------|--------|-----------|--------|
| 1 | `cisco:cybervision:syslog` | Cyber Vision Center (10.100.114.6) | UDP syslog → port 516 | **Available** — actively ingesting |
| 2 | `cisco:iosxe:syslog` | IE3400 (192.168.205.2) | UDP syslog | **Available** — actively ingesting |
| 3 | `cisco:ise:syslog` [AI-SUGGESTED] | Cisco ISE | UDP syslog | **Gap-Demo** — not yet seen in data, recommended for full ITS security picture |

---

## Enriched Use Case List

| # | Use Case | Sources | Priority | Type |
|---|---------|---------|----------|------|
| UC1 | Cabinet door open correlated with CV security event = physical breach risk alert | IOS-XE + Cyber Vision | **P0** | Correlation |
| UC2 | New device detected on OT network (unauthorized asset) | Cyber Vision | **P0** | Detection |
| UC3 | Port scan detected within OT network | Cyber Vision | **P0** | Detection |
| UC4 | Configurable risk score based on time proximity between door + security event | IOS-XE + Cyber Vision | **P0** | Risk |
| UC5 | Asset inventory map with geo-coordinates of cabinet locations | Cyber Vision | **P1** | Visibility |
| UC6 | Trend analysis of security events over time | Cyber Vision | **P1** | Analytics |
| UC7 | ISE authentication failures correlated with cabinet access | ISE [AI-SUGGESTED] | **P2** | Correlation |
| UC8 | Network anomaly detection (volume spikes, unusual protocols) | Cyber Vision | **P2** | Detection |

---

## Research Gaps & Assumptions

| # | Gap | Assumption Made | Confidence |
|---|-----|----------------|------------|
| G1 | ISE syslog format not confirmed in screenshots | Using standard Cisco ISE CEF syslog format per documentation | High |
| G2 | IE3400 door alarm exact syslog format | `%ENV-3-ALARM_INPUT_TRIGGERED: Alarm input [1/2] [Description] is triggered` per IOS-XE documentation | High |
| G3 | Index names not visible in screenshots (index=_x was wildcard) | Proposing `cisco_its_security` and `cisco_its_network` | Medium |
| G4 | Econolite Cobalt data not ingested to Splunk | Treating as Out of Scope; visible in CV inventory only | High |
| G5 | Geo coordinates for cabinet devices | Will use known ITS America 2026 venue (Washington DC area) for demo | Medium |
| G6 | IR1101 generating its own syslog | IR1101 syslog likely similar to IOS-XE; will use same sourcetype | Medium |
