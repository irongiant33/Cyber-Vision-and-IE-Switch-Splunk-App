# Integration Guide — ITS America Security Demo
## cisco_its_demo v1.0.0

---

## Data Source 1: Cisco Cyber Vision

**Device:** Cisco Cyber Vision (10.100.114.6)
**Protocol:** CEF over syslog (UDP/TCP)
**Target Index:** `cisco_its_security`
**Sourcetype:** `cisco:cybervision:syslog`

### Configuration on Cyber Vision

1. Navigate to Administration → Notifications → Syslog
2. Add a new syslog destination:
   - **Server:** Splunk HF or Splunk Cloud HEC proxy IP
   - **Port:** 516 (or configured syslog port)
   - **Format:** CEF
3. Enable event categories: Security Events, New Components, Port Scans
4. Test by triggering a new device discovery

### Verification SPL

```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| stats count latest(_time) AS last_event BY host
| eval last_event=strftime(last_event,"%Y-%m-%d %H:%M:%S")
| sort -last_event
```

**Expected:** Rows for 10.100.114.6 with recent timestamps.

---

## Data Source 2: Cisco IE3400

**Device:** Cisco IE3400 (192.168.205.2)
**Protocol:** IOS-XE syslog (UDP 514)
**Target Index:** `cisco_its_network`
**Sourcetype:** `cisco:iosxe:syslog`

### Configuration on IE3400

```
! On IE3400 IOS-XE CLI:
configure terminal
logging host <SPLUNK_SYSLOG_IP> transport udp port 514
logging trap informational
logging origin-id hostname
logging source-interface Vlan1
end
```

To enable environmental alarm reporting:

```
alarm-contact 1 description "Cabinet Door"
alarm-contact 1 trigger closed-to-open
alarm-contact 1 severity major
```

### Verification SPL

```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog"
| stats count latest(_time) AS last_event BY host
| eval last_event=strftime(last_event,"%Y-%m-%d %H:%M:%S")
```

**Expected:** Rows for 192.168.205.2 with recent timestamps.

---

## Data Source 3: Cisco ISE [Gap-Demo]

**Device:** Cisco ISE (not present in demo lab)
**Protocol:** Syslog (UDP 1468 / TCP 1468)
**Target Index:** `cisco_its_security`
**Sourcetype:** `cisco:ise:syslog`

### Configuration on ISE (when available)

1. Navigate to Administration → System → Logging → Remote Logging Targets
2. Add target: Name=Splunk, Host=\<syslog_ip\>, Port=1468, Facility=LOCAL6
3. Navigate to Logging Categories and enable: Authentication and Authorization, AAA Audit
4. Enable CEF output format for Splunk compatibility

### Verification SPL

```spl
index=cisco_its_security sourcetype="cisco:ise:syslog"
| stats count BY host
```

**Expected:** Rows when ISE is configured. Simulator provides test events without ISE.

---

## Splunk Cloud HEC Setup

For each data source, create a dedicated HEC token:

1. Settings → Data Inputs → HTTP Event Collector → New Token
2. Token name: `cisco_its_security_hec` or `cisco_its_network_hec`
3. Check "Enable indexer acknowledgment" for reliability
4. Assign to appropriate index
5. Copy the token value — configure on the syslog forwarder (SC4S or HF):
    - for `cisco_its_security_hec` 164a9688-f9c1-46f2-ab22-612e8c27862d
    - for `cisco_its_network_hec` d1402390-8ee2-4dfd-94d5-4fe0cd9946c1s

### SC4S Configuration (recommended for syslog sources)

If using Splunk Connect for Syslog (SC4S) as the syslog aggregator:

```yaml
# /opt/sc4s/env_file
SC4S_DEST_SPLUNK_HEC_DEFAULT=https://<cloud>.splunkcloud.com:443
SC4S_DEST_SPLUNK_HEC_TOKEN=<token_value>

# Cisco Cyber Vision → cisco:cybervision:syslog
# SC4S auto-identifies CEF from Cyber Vision using device vendor match
```
