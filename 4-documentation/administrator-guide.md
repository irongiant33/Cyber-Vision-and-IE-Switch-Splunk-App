# Administrator Guide — ITS America Security Demo
## cisco_its_demo v1.0.0 | Splunk Cloud

---

## Index Configuration

### Required Indexes

| Index | Purpose | Source | Retention |
|---|---|---|---|
| `cisco_its_security` | Cyber Vision + ISE security events | HEC | 90 days |
| `cisco_its_network` | IE3400 IOS-XE operational events | HEC | 90 days |

**Creating indexes on Splunk Cloud:**
1. Navigate to Settings → Indexes
2. Click New Index
3. Set name, retention (90 days = 7776000 seconds), and max size (50GB security, 25GB network)

---

## HEC Token Configuration

### Token 1: cisco_its_security_hec
- **Purpose:** Receives Cyber Vision and ISE syslog events
- **Destination index:** `cisco_its_security`
- **Source type:** Leave blank (forwarding device or SC4S sets sourcetype)
- **Create:** Settings → Data Inputs → HTTP Event Collector → New Token

### Token 2: cisco_its_network_hec
- **Purpose:** Receives IE3400 IOS-XE syslog events
- **Destination index:** `cisco_its_network`
- **Source type:** Leave blank
- **Create:** Settings → Data Inputs → HTTP Event Collector → New Token

---

## Sourcetype Configuration

All sourcetype parsing is handled by `props.conf` in the app. No manual configuration required.

| Sourcetype | KV Mode | Time Format | Index |
|---|---|---|---|
| cisco:cybervision:syslog | auto (CEF) | CEF auto | cisco_its_security |
| cisco:iosxe:syslog | none + EXTRACT | `%b %e %H:%M:%S` | cisco_its_network |
| cisco:ise:syslog | auto | auto | cisco_its_security |

---

## RBAC Configuration

The app uses standard Splunk RBAC. Recommended roles:

| Role | Access | Purpose |
|---|---|---|
| `sc_admin` | Full write access | App administration, alert configuration |
| `power` | Write access to lookups | Security analyst — can update device_locations.csv |
| `user` | Read-only access | SOC viewer, dashboard consumer |

---

## Lookup Management

### device_locations.csv
**Location:** `cisco_its_demo/lookups/device_locations.csv`
**Managed by:** Security administrator

To add a new device:
1. Download the CSV from Settings → Lookups → Lookup table files
2. Add a new row with the device's IP, location, and cabinet zone
3. Upload the updated CSV

**Required fields:** `device_ip, device_name, vendor, model, location_name, lat, lon, cabinet_zone, role`

### risk_weights.csv
**Location:** `cisco_its_demo/lookups/risk_weights.csv`
**Managed by:** Security architect

Adjust `risk_base_score` values (0-100) to tune risk sensitivity per event type.

---

## Alert Configuration

### Adjusting the Risk Window

The default correlation window is 15 minutes. To change:
1. Navigate to Settings → Advanced Search → Search Macros
2. Find `its_risk_window`
3. Update the `Definition` value (seconds): 300=5m, 900=15m, 1800=30m

### Alert Email Recipients

1. Navigate to Settings → Searches, Reports, and Alerts
2. Find the desired alert
3. Edit → Trigger Conditions → Add Actions → Send Email
4. Update the recipient address

---

## Troubleshooting

| Symptom | Likely Cause | Resolution |
|---|---|---|
| No CV events appearing | HEC token misconfigured | Verify token points to cisco_its_security index |
| Door alarms not showing | IE3400 syslog not reaching Splunk | Check syslog server IP on IE3400 CLI: `show logging` |
| Risk Correlation shows 0 | Indexes empty or time range too narrow | Extend time range to last 7 days for testing |
| Fields not extracted | sourcetype mismatch | Verify event sourcetype matches props.conf stanza names |
