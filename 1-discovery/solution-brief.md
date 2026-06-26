# ITS America Security Demo — Solution Brief

**Customer focus:** Transportation agencies and city IT and operations teams  
**Engagement:** ITS America 2026 Conference Demo  
**Prepared for:** Executives and operations leaders evaluating integrated security for intelligent transportation systems

---

## 1. Executive Summary

Roadway cabinets and operational technology networks generate valuable signals—but they often live in separate tools, reported by different teams, and reviewed on different timelines. This demonstration shows how Cisco and Splunk work together to unify physical cabinet activity with OT network security events, so when a cabinet is accessed and the network shows suspicious behavior at the same time, your organization sees it immediately—using a correlation window you control.

---

## 2. The Challenge — Siloed Security Data in Transportation Infrastructure

Modern transportation and smart infrastructure depend on field assets—roadside cabinets, sensors, controllers, and the networks that connect them. Each layer produces its own alerts:

- **Physical access** events may appear in device or facility logs, separate from cybersecurity monitoring.
- **OT network** activity—such as unexpected devices or probing behavior—may be visible only to specialized industrial security tools.
- **Enterprise identity and access** context may sit with IT security teams using different dashboards and review cadences.

When these signals stay siloed, organizations answer critical questions slowly, or not at all: Was that cabinet opening routine maintenance—or did it coincide with something unusual on the OT network? Without a shared timeline and a shared way to score risk, teams default to manual correlation, phone calls, and after-the-fact forensics.

---

## 3. The Solution — Cisco + Splunk Integrated Security for ITS Deployments

This solution brings together Cisco visibility at the edge and in the OT environment—Cyber Vision for industrial network security insight, IE3400 switching for physical cabinet awareness via door-open alarms, and (for environments that adopt it) Cisco identity services for access context—and streams that information into Splunk Cloud.

Splunk becomes the operational nerve center: one place to see correlated physical and cyber activity, prioritize what matters, and tune how strict “at the same time” should be for your agency. The same platform supports dashboards for leadership, maintenance, and security analysts without asking each group to master a different stack of tools.

---

## 4. How It Works — Three Simple Steps

**Step 1 — Observe:** Cisco systems at the edge capture what is happening in the real world—when a cabinet door opens, when the OT fabric reports a new device or scanning behavior, and (where deployed) who is accessing the network. Those observations are delivered continuously into Splunk.

**Step 2 — Correlate:** Splunk aligns events in time and context so related physical and cyber signals surface as a single story. You are not forced into a vendor-defined notion of “simultaneous”; your team sets the correlation window that matches how you operate and the risks you care about.

**Step 3 — Act:** Operations, maintenance, and security see the same evidence—prioritized risk, timestamps, and enough detail to decide next steps—whether that is dispatch, escalation, or documented closure after verification.

---

## 5. Key Capabilities

- **Unified visibility** across cabinet physical alarms and OT security telemetry in one Splunk environment.
- **Time-based correlation** between door-open activity and Cyber Vision detections such as new devices or port scans.
- **Adjustable risk windows** so agencies can align alerting with maintenance practices, geography, and tolerance for false positives.
- **Role-aware value** for operations leaders (health and status), maintenance teams (detailed device and alarm context), and IT security (OT anomaly lineage).
- **Splunk Cloud delivery** so teams can scale search, retention, and collaboration without standing up new data center capacity for the demo path.
- **Evidence-rich narratives**—not just “something happened,” but what happened, when, and in what combination.
- **Foundation for identity context** where Cisco identity services are part of the deployment, extending OT and physical signals with access-layer transparency.
- **Governance alignment** with industrial and critical-infrastructure cybersecurity frameworks your stakeholders already recognize.

---

## 6. Demo Scenario — Cabinet Door and Network Activity Together

Imagine a maintenance window that was not scheduled—or an access event you cannot immediately explain. At the ITS America demonstration, we show a realistic chain of events:

1. Someone opens a **roadway cabinet**, which triggers a **physical alarm** on the Cisco IE3400 platform.
2. **At the same time**, **Cisco Cyber Vision** reports OT network activity consistent with **discovery or reconnaissance**—for example, a **new device** appearing where none should, or a **port scan** across devices on the industrial segment.
3. Splunk **connects those moments** and **highlights the combined risk**, so the conversation shifts from “we have two separate tickets” to “we have one coordinated incident story.”

The point is not fear—it is **faster clarity**. Combined physical and cyber insight is more actionable than either signal in isolation.

---

## 7. Configurable Risk Tolerance — Your Definition of “At the Same Time”

Every transportation agency balances **sensitivity** and **practicality** differently. A dense urban network with frequent vendor access may need a **wider correlation window** and stricter filtering. A remote corridor with infrequent physical access may want a **tighter window** and more aggressive alerting.

This approach respects that reality. **You define the correlation timeframe**—from minutes up to an hour—so leadership, security, and operations agree on what “coincident” means for your environment. Splunk applies that policy consistently, and you can adjust it as seasons, construction, or staffing change.

---

## 8. Compliance Coverage — IEC 62443 and NERC CIP Alignment

Agencies responsible for critical infrastructure are routinely measured against recognized security frameworks.

- **IEC 62443** emphasizes secure industrial automation and control systems, including visibility into network assets, detection of anomalous behavior, and operational practices that support **identification, protection, detection, and response** across the OT lifecycle. Unifying OT detections with physical access evidence strengthens **detection** and **response** storytelling for audits and executive reporting.

- **NERC CIP** focuses on protecting bulk electric system cyber assets through controlled access, monitoring, and **detectable** security events with **accountability**. While every entity maps controls to its own asset list and registration model, the demonstration illustrates how **monitoring and evidence collection** from Cisco platforms can converge in Splunk to support **reviewable, time-stamped** records when incidents overlap physical and logical layers.

*Note: Framework alignment describes how the solution supports common control themes. Formal compliance status always depends on your registered assets, policies, and attestation process.*

---

## 9. Next Steps — How to Get Started

1. **Align stakeholders** from operations, field maintenance, and IT security on the top three questions you want Splunk to answer first (for example, cabinet access with OT anomalies, unknown devices, and scanning behavior).
2. **Confirm data sources**—Cyber Vision, IE3400 cabinet alarms, and optional identity integrations—and agree on retention and access roles for Splunk Cloud.
3. **Pilot correlation windows** with real maintenance schedules so alerts reflect how your agency actually works in the field.
4. **Run a guided demonstration** like the ITS America scenario, then translate lessons into a short rollout plan: dashboards, alert routing, and runbooks your teams will own.

**Contact your Cisco and Splunk teams** to schedule a deeper architecture session, scope production deployment, and map this demonstration to your agency’s compliance and operations requirements.
