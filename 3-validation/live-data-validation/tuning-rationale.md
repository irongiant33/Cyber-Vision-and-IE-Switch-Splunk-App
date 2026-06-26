# Tuning Rationale — Phase 2.5
## ITS America Security Demo / cisco_its_demo

**Date:** 2026-05-12

---

## Alert Thresholds

### Cabinet Physical Breach Risk Alert
- **Correlation window:** 15 minutes (macros.conf `its_risk_window = 900`)
- **Rationale:** 15 minutes balances detection sensitivity with false-positive tolerance. A shorter window (5m) may miss slow-moving attackers; a longer window (30m+) creates noise from unrelated events.
- **Tuning:** Adjust `its_risk_window` in macros.conf. No code change required.

### High Risk Correlation Score Alert
- **Threshold:** risk_score >= 80
- **Rationale:** Score of 80 corresponds to events within 5 minutes — strong temporal correlation indicating probable intentional breach.

---

## Props.conf Tuning Notes

### KV_MODE=auto for cisco:cybervision:syslog
- **Rationale:** CEF extension fields (e.g., `SCVEventtype`, `cmp-a`, `cmp-b`) are key=value pairs in the extension section. `KV_MODE=auto` extracts these automatically.
- **Risk:** May extract unintended fields from event noise. Monitor with `| fieldsummary` if field count seems high.

### TIME_FORMAT for IOS-XE
- **Pattern:** `%b %e %H:%M:%S` (e.g., `Jan  5 14:23:45`)
- **Rationale:** Standard IOS-XE syslog format. Verify against actual events — some IE3400 firmwares include year.
