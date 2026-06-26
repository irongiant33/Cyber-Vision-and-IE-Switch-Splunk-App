# Customer Value Assessment — ITS America Security Demo

---

## Section 1: Success Criteria

| Criterion | Target | How Measured |
|---|---|---|
| Physical breach detection | < 5 min from door open to alert | Alert dispatch.earliest_time=-5m |
| Correlated incident display | Door + CV event visible in single dashboard row | Risk Correlation table |
| Risk threshold configurability | Tunable without code changes | its_risk_window macro |
| OT device discovery | New devices appear within 1 refresh cycle | CV new_component events |
| Demo scenario execution | Door open → alert → dashboard in < 3 minutes | Live demo execution |

---

## Section 2: Splunk Cloud DSA Sizing

| Resource | Recommendation | Basis |
|---|---|---|
| Ingest Volume | ~1 GB/day | Cyber Vision (800MB) + IE3400 (200MB) estimated |
| Search Workload | Standard Splunk Cloud tier | 5 dashboards, 4 scheduled alerts |
| Storage | 90-day retention × ~1 GB/day = ~90 GB | Per index-routing-table.md |
| Recommended Tier | Splunk Cloud Standard (5 GB/day) | Headroom for growth + ISE addition |

---

## Section 3: Business Value

### Reduced Mean Time to Detect (MTTD)
Without the app: Security teams must manually correlate door access logs (from badge readers or camera systems) with network security events. This cross-system correlation may take hours or days.

With the app: Automated correlation happens every 5 minutes. A door open + port scan correlation triggers an alert before the potential attacker leaves the premises.

**Estimated MTTD reduction:** From hours (manual) to < 5 minutes (automated)

### IEC 62443 Compliance Support
The demo addresses IEC 62443 Zone & Conduit model requirements:
- Physical zone boundary monitoring (cabinet door state)
- Network security monitoring within OT zones
- Correlated cross-domain event detection

### NERC CIP Relevance
For energy sector customers, the solution supports:
- CIP-006: Physical Security — monitoring of physical access to cyber assets
- CIP-007: System Security — OT network port scan detection

---

## Section 4: Gap Analysis Impact

| Gap | Cost to Fill | Business Value |
|---|---|---|
| ISE deployment (identity context) | ~$50K hardware + 4 weeks | Who opened the cabinet? — critical for incident response |
| ERSPAN validation | ~4 hours engineering | Ensures Cyber Vision sees all OT traffic |
| Site coordinates update | ~1 hour | Accurate geospatial asset map |

---

## Section 5: Recommended Production Deployment

1. **Phase 1 (Now):** Deploy with existing IE3400 + Cyber Vision data sources
2. **Phase 2 (60 days):** Add Cisco ISE for identity context
3. **Phase 3 (90 days):** Expand to additional cabinet locations / sites
