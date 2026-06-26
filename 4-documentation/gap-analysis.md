# Gap Analysis — ITS America Security Demo
## Prescriptive Procurement Guide for Gap-Demo Sources

---

## Executive Summary

The ITS America Security Demo uses 2 Available data sources (Cisco Cyber Vision, IE3400) and 1 Gap-Demo source (Cisco ISE). This document provides prescriptive procurement guidance for the Gap-Demo source and identifies capability gaps that would be addressed by adding ISE.

---

## Gap Source 1: Cisco ISE (Identity Services Engine)

### Current State
The demo lab does not include a Cisco ISE deployment. The `cisco:ise:syslog` sourcetype is fully implemented in props.conf, eventtypes.conf, tags.conf, and the simulator — but no live data flows in the demo.

### Business Value of Adding ISE
| Capability | Without ISE | With ISE |
|---|---|---|
| Who opened the cabinet door? | Device IP only | Username + device identity |
| Was the access authorized? | Unknown | Policy-based yes/no |
| Failed access attempts | Unknown | Visible in Authentication dashboard |
| Rogue device network access | Cyber Vision detects device | ISE can block unauthorized devices |

### Procurement Recommendation
| Item | SKU/Product | Rationale |
|---|---|---|
| Cisco ISE Base License | ISE-PLS-LIC | 1 license per managed device; enables RADIUS |
| Cisco ISE Advantage License | ISE-ADV-LIC | Enables TrustSec, pxGrid integration with Cyber Vision |
| Virtual Appliance | SNS-3695-K9 | Recommended for medium deployments |

**Estimated Timeline:** 4-6 weeks for procurement + basic deployment

### Integration Impact on This App
When ISE is deployed:
- `cisco:ise:syslog` events will flow to `cisco_its_security` index
- Authentication data model will populate (confirmed via tags.conf)
- The Asset Map dashboard will show authenticated users per device
- Physical breach alerts can include "who authenticated" context

### Recommended Next Step
Run a Cisco ISE POC using the simulator data to validate the integration design before purchasing.

---

## Additional Capability Gaps Identified

### Gap 2: Splunk Maps+ App (for Asset Map visualization)
**Current state:** Asset Map dashboard shows a table with lat/lon coordinates.
**Enhancement:** Splunk Maps+ app provides a proper geospatial choropleth map.
**Cost:** Included with Splunk Cloud Enterprise or available via Splunkbase (free).
**Effort:** Install app, update asset_map.xml to use `splunk.map` visualization type.

### Gap 3: Actual Site Coordinates in device_locations.csv
**Current state:** device_locations.csv uses Washington DC proxy coordinates (38.9, -77.0).
**Enhancement:** Update with actual Roadways Cabinet GPS coordinates from field survey.
**Effort:** 1 hour — field survey + CSV update.

### Gap 4: ERSPAN Mirror Traffic Analysis
**Current state:** Cyber Vision monitors traffic via ERSPAN mirror from IE3400.
**Enhancement:** If ERSPAN is not configured, Cyber Vision will not see OT device communications. Validate ERSPAN configuration on IE3400.
**Verification:**
```
! On IE3400:
show monitor session 1
! Should show ERSPAN source and destination configured
```

---

## Prioritized Roadmap

| Priority | Gap | Effort | Business Impact |
|---|---|---|---|
| 1 | Configure ERSPAN on IE3400 | Low (hours) | Enables Cyber Vision OT visibility |
| 2 | Update device_locations.csv coordinates | Low (hours) | Accurate geospatial mapping |
| 3 | Install Splunk Maps+ app | Low (minutes) | Better visual asset map |
| 4 | Deploy Cisco ISE | High (weeks) | Identity context for physical breach alerts |
