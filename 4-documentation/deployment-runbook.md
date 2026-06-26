# Deployment Runbook — ITS America Security Demo
## cisco_its_demo v1.0.0 | Splunk Cloud

---

## Pre-Deployment Checklist

- [ ] Splunk Cloud instance provisioned (Victoria experience)
- [ ] Admin credentials available
- [ ] cisco_its_demo-1.0.0.tar.gz package ready
- [ ] Cisco Cyber Vision IP confirmed (10.100.114.6)
- [ ] Cisco IE3400 IP confirmed (192.168.205.2)
- [ ] Syslog connectivity from devices to Splunk verified

---

## Step 1: Create Indexes

1. Log into Splunk Cloud as sc_admin
2. Navigate to Settings → Indexes → New Index

**Index 1:**
- Name: `cisco_its_security`
- Max Size: 50 GB
- Retention: 90 days

**Index 2:**
- Name: `cisco_its_network`
- Max Size: 25 GB
- Retention: 90 days

**Verification:**
```spl
| rest /services/data/indexes
| search title IN (cisco_its_security, cisco_its_network)
| table title, maxTotalDataSizeMB, frozenTimePeriodInSecs
```

---

## Step 2: Install the App

1. Navigate to Apps → Manage Apps → Install App from File
2. Upload `cisco_its_demo-1.0.0.tar.gz`
3. Click Upload → Restart if required

**Verification:**
```spl
| rest /services/apps/local
| search title="Cisco ITS Security Demo"
| table title, version, disabled
```

---

## Step 3: Create HEC Tokens

**Token 1: cisco_its_security_hec**
1. Settings → Data Inputs → HTTP Event Collector → New Token
2. Name: `cisco_its_security_hec`
3. Default Index: `cisco_its_security`
4. Allowed Indexes: `cisco_its_security`
5. Save and copy the token value: 164a9688-f9c1-46f2-ab22-612e8c27862d

**Token 2: cisco_its_network_hec**
1. New Token: `cisco_its_network_hec`
2. Default Index: `cisco_its_network`
3. Allowed Indexes: `cisco_its_network`
4. Save and copy the token value: d1402390-8ee2-4dfd-94d5-4fe0cd9946c1

---

## Step 4: Configure Cisco Cyber Vision Syslog

1. SSH to Cyber Vision management interface (10.100.114.6)
2. Navigate to Administration → Notifications → Syslog
3. Add destination with the SC4S or Heavy Forwarder IP
4. Enable CEF format, port 516

**Verification (wait 2 minutes after config):**
```spl
index=cisco_its_security sourcetype="cisco:cybervision:syslog"
| stats count BY host
```

---

## Step 5: Configure Cisco IE3400 Syslog

SSH to the IE3400 (192.168.205.2) and run:

```
configure terminal
logging host <SYSLOG_SERVER_IP> transport udp port 514
logging trap informational
end
write memory
```

**Verification:**
```spl
index=cisco_its_network sourcetype="cisco:iosxe:syslog"
| stats count BY host
```

---

## Step 6: Update device_locations.csv

1. Settings → Lookups → Lookup Table Files
2. Find `device_locations` in cisco_its_demo app
3. Download and review
4. Update `lat`/`lon` with actual site coordinates if known
5. Upload the updated CSV

---

## Step 7: Configure Alert Notifications

For each alert in Settings → Searches, Reports, and Alerts:
1. Click Edit → Edit Alert
2. Navigate to Trigger Actions → Add Actions → Send Email
3. Enter recipient: ops@company.com (substitute actual address)
4. Save

---

## Step 8: End-to-End Verification

Run the full verification suite from `3-validation/live-data-validation/validation-guide.md`.

1. Verify data in both indexes (Step 1-2 of validation guide)
2. Trigger a test door open event
3. Verify Risk Correlation dashboard shows the correlated event
4. Confirm alert fires within 5 minutes

---

## Rollback

If deployment fails:
1. Disable the app: Apps → Manage Apps → cisco_its_demo → Disable
2. Restore previous app version if applicable
3. Contact Cisco SE for assistance

---

## Post-Deployment Sign-Off

| Check | Verified By | Date |
|---|---|---|
| Both indexes created | | |
| App installed, version 1.0.0 | | |
| HEC tokens created (2) | | |
| CV syslog sending to Splunk | | |
| IE3400 syslog sending to Splunk | | |
| Risk Correlation dashboard functional | | |
| Test door open correlated successfully | | |
| Alerts configured with correct recipients | | |
