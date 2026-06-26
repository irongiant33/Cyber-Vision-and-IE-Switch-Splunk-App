# User Guide — ITS America Security Demo
## cisco_its_demo v1.0.0

---

## Getting Started

After installation, navigate to the **Cisco ITS Security Demo** app in the Splunk Cloud App menu. The app opens to the Security Overview dashboard.

---

## Dashboard Guide

### 1. Security Overview (security_overview.xml)

**Purpose:** High-level KPI summary and event activity feed.

**KPIs:**
- **Door Alarms** — Count of IE3400 cabinet door open/close events in the time range
- **CV Security Events** — Cyber Vision security event count (port scans, new devices)
- **New Devices** — New OT components discovered by Cyber Vision
- **Port Scans** — Port scan events detected in the OT network

**Charts:**
- **Event Timeline** — Column chart showing security event volume over time
- **Recent Events** — Live table of the most recent security events across all sourcetypes

**How to use:** Start here for the daily morning review. If Door Alarms and CV Security Events are both elevated in the same time window, navigate to the Risk Correlation dashboard.

---

### 2. Risk Correlation (risk_correlation.xml)

**Purpose:** The headline demo dashboard — shows physical+cyber event correlations with a configurable risk window.

**Inputs:**
- **Time Range** — Standard Splunk time picker
- **Risk Correlation Window** — Time window for pairing door events with CV events (5m, 15m, 30m, 1h, 4h)
- **Min Risk Score** — Minimum score threshold for the correlated events table

**KPIs:**
- **Correlated Incidents** — Count of door+CV event pairs within the correlation window
- **Max Risk Score** — Highest risk score in the current time range

**Charts:**
- **Risk Events Over Time** — Trend of security event activity

**Table: Correlated Events**
- Shows each correlated door+CV event pair
- Columns: Time, Device, Door Event, CV Event, Time Delta (seconds), Risk Score
- Sort by Risk Score descending to see highest-priority incidents first

**How to use for demos:**
1. Trigger a door open event in the lab cabinet
2. Run a port scan or have Cyber Vision detect a new device
3. Set Risk Correlation Window to 15m and observe the correlated incident appear
4. Adjust the window up/down to show how the risk threshold is tunable

---

### 3. Cyber Vision Events (cyber_vision_events.xml)

**Purpose:** Deep-dive explorer for all Cisco Cyber Vision events.

**Inputs:**
- **Time Range** — Standard Splunk time picker
- **CV Event Type** — Filter by port_scan, new_component, or all events

**Content:**
- **Total CV Events** — KPI count
- **CV Events by Type** — Pie chart breakdown
- **CV Event Timeline** — Activity over time
- **Port Scan Details** — Table showing scanner (src) and target (dest) IPs, protocol
- **New Devices Detected** — Table of newly discovered OT components
- **All CV Events** — Full event log

---

### 4. Cabinet Status (cabinet_status.xml)

**Purpose:** IE3400 door state and network health monitoring.

**Content:**
- **Door Alarms** — KPI count of alarm events
- **Last Door Open** — Most recent door open timestamp
- **Door Alarm History** — Line chart of alarm frequency over time
- **IOS-XE Event Types** — Bar chart of event mnemonic breakdown
- **Device Connectivity** — Interface up/down table
- **IOS-XE Event Log** — Full event table

---

### 5. Asset Map (asset_map.xml)

**Purpose:** Device inventory with location context.

**Content:**
- **Active Devices** — KPI count of unique devices seen
- **Device Location Table** — Devices with lat/lon, cabinet zone, and role
- **Devices by Cabinet Zone** — Summary counts by zone
- **Full Device Inventory** — Complete device list from both indexes

---

## Alerts

The app includes 4 scheduled alerts:

| Alert | What It Detects | Schedule |
|---|---|---|
| Cabinet Physical Breach Risk | Door open + CV security event within 15m | Every 5 minutes |
| New OT Device Detected | Unrecognized device discovered by Cyber Vision | Every 5 minutes |
| Port Scan in OT Network | Active port scanning against OT devices | Every 5 minutes |
| High Risk Correlation Score | Correlated events with score >= 80 | Every 5 minutes |

Alerts email the configured recipient. Suppression is set to 30 minutes to prevent notification storms.
