# 03 — Volume × Value Analysis
# Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Source material: scenario-input.md, 01-cognitive-load-map.md, 02-delegation-suitability-matrix.md
> Author: ATX Stage 3 synthesis

---

## 1. Streams and Scoring Assumptions

### 1.1 Four streams under evaluation

| Stream ID | Stream name | Volume/day [SCENARIO] | Avg time/case [SCENARIO] | Annual burden (hrs) [INFERRED] |
|-----------|-------------|----------------------|--------------------------|-------------------------------|
| S1 | ETA inquiries | ~400 | 4 min | ~4,267 hrs |
| S2 | Delivery exceptions | ~180 | 12 min | ~7,200 hrs |
| S3 | Dispatch adjustments | ~90 | 18 min | ~5,400 hrs |
| S4 | Billing disputes | ~60 | 28 min | ~5,600 hrs |

Annual hours calculated as: volume/day × avg_time_mins / 60 × 250 working days.

### 1.2 Scoring model

Three dimensions scored 1–5 for each stream. Composite weighted score = (Volume × 0.4) + (Value × 0.4) + (Feasibility × 0.2).

The weighting rationale:
- **Volume (0.4):** Higher weight because pure volume is the most reliable signal for automation ROI at this scale — more cases handled means more time saved per unit of build investment.
- **Value (0.4):** Equal weight to volume because high-volume/low-value automation can be a red herring; value per case and downstream business impact (customer retention, dispute resolution speed, revenue risk reduction) are equally important to the COO's business case.
- **Feasibility (0.2):** Lower weight because feasibility answers "can we build it?" not "should we?" — a low feasibility score should trigger design investment, not stream exclusion. However, it is a real constraint that limits near-term ROI.

### 1.3 Dimension definitions

**Volume signal (1 = <50/day, 5 = >300/day):**

| Score | Volume range |
|-------|-------------|
| 1 | <50/day |
| 2 | 50–100/day |
| 3 | 101–200/day |
| 4 | 201–300/day |
| 5 | >300/day |

**Value signal (1 = low impact per case, 5 = high impact per case):**

Value is defined as: (a) hours saved per automated case, (b) customer satisfaction improvement, (c) revenue protection or risk reduction, (d) agent quality of life / cognitive burden reduction.

**Feasibility signal (1 = major blockers; 5 = buildable now with confirmed data/systems):**

Feasibility reflects current-state system access, data availability, and rule codifiability — not eventual possibility.

---

## 2. Comparative Scoring Table

| Stream | Volume signal | Volume rationale | Value signal | Value rationale | Feasibility signal | Feasibility rationale | Weighted score |
|--------|:---:|---|:---:|---|:---:|---|:---:|
| S1 — ETA inquiries | 5 | 400/day — highest volume; represents ~48% of all daily cases [SCENARIO] | 3 | Moderate value per case (4 min saved); very high customer satisfaction impact (the 5-min delay in Artefact 3 is a direct dissatisfier); low revenue risk per case | 4 | CRM has confirmed REST API; delivery window data in CRM now; standard case is fully lookup-based. Blocker: GPS integration for TC-02 is separate and scoped out of Wave 1 | **(5×0.4) + (3×0.4) + (4×0.2) = 2.0 + 1.2 + 0.8 = 4.0** |
| S2 — Delivery exceptions | 3 | 180/day — second highest; 12 min/case creates 7,200 hrs/year burden | 4 | High value: 12 min saved per automated classification + data-pack; dispatcher cognitive load significantly reduced; downstream billing consequence if exceptions are poorly documented | 2 | Major blockers: SOP is stale/fictional; §4.3 blank; dispatch console has no confirmed API; damage decisions are HUMAN_ONLY; classification is the only automatable sub-cluster | **(3×0.4) + (4×0.4) + (2×0.2) = 1.2 + 1.6 + 0.4 = 3.2** |
| S3 — Dispatch adjustments | 2 | 90/day — lowest absolute volume at this tier | 4 | High value per case: 18 min/case; wrong decisions cascade across route; time-critical means dispatcher error rate under pressure is high | 1 | Dispatch console is Java/Citrix with no confirmed API; routing decisions are safety-consequential; no codified rules; HUMAN_ONLY for resolution. No feasible automation path in near term | **(2×0.4) + (4×0.4) + (1×0.2) = 0.8 + 1.6 + 0.2 = 2.6** |
| S4 — Billing disputes | 1 | 60/day — lowest volume; but highest time per case (28 min) | 5 | Highest value per case: revenue risk, customer retention (Hayes & Sons C-04451 has £10,272 open receivable), audit/governance exposure, credit authority gap. Unresolved disputes compound. | 2 | Aurum write constraint is structural (batch-only, no write API, 48h turnaround) — limits all resolution tasks to HUMAN_ONLY or HUMAN_LED. Pattern analysis (TC-14) is feasible but resolution is not. | **(1×0.4) + (5×0.4) + (2×0.2) = 0.4 + 2.0 + 0.4 = 2.8** |

### Ranking summary

| Rank | Stream | Weighted score | Archetype ceiling (from artifact 02) |
|------|--------|:---:|---|
| 1 | S1 — ETA inquiries | **4.0** | AGENT_LED_WITH_OVERSIGHT (TC-01) |
| 2 | S2 — Delivery exceptions | **3.2** | AGENT_LED_WITH_OVERSIGHT (TC-04); HUMAN_ONLY for resolution |
| 3 | S4 — Billing disputes | **2.8** | AGENT_LED_WITH_OVERSIGHT (TC-14); HUMAN_ONLY for resolution |
| 4 | S3 — Dispatch adjustments | **2.6** | HUMAN_ONLY throughout |

---

## 3. Priority Decision

### Primary target stream: S1 — ETA Inquiries

**Justification across all three dimensions:**

- **Volume:** 400 cases/day represents the single largest call on Customer Ops time in terms of case count. At 4 min/case, automating 80% of TC-01 (standard ETA responses) saves ~21 hours/day or ~5,333 hours/year for the Customer Ops team. This is the clearest volume ROI in the function. [SCENARIO/INFERRED]

- **Value:** While per-case value is moderate (ETA inquiries are not revenue-critical), the aggregate customer experience impact is significant. Artefact 3 shows a 5-minute response gap for a basic GPS question — a gap entirely caused by data not being surfaced, not by agent incompetence. Customers who receive instant, accurate ETAs are measurably more satisfied; customers on hold for 22 minutes (Artefact 2 reference) become dispute-prone. ETA automation directly reduces the inbound inquiry volume that causes hold-time problems.

- **Feasibility:** CRM (Salesforce) has confirmed REST APIs [SCENARIO]. The standard ETA case (TC-01) requires only CRM data — no GPS integration, no dispatch console access. For TC-01, all required data is available now. The agent can be built, tested, and deployed for TC-01 without resolving any of the major system integration blockers. GPS-narrowed ETA (TC-02) is a Wave 2 feature gated on driver app API confirmation.

- **Stakeholder fit:** After two failed automation projects, Sarah Whitmore needs a visible, low-risk win. A supervised ETA agent that handles standard lookups — not routing decisions, not billing, not damage — is the right complexity level for trust-building. It demonstrates agent value on a high-frequency use case without touching the sensitive domains where prior projects failed.

### Runner-up stream: S2 — Delivery exceptions (exception intake/classification only)

**Why S2 is second:**

The 7,200 hr/year burden is the highest in absolute terms. The intake and classification step (TC-04) is automatable at AGENT_LED_WITH_OVERSIGHT — pattern recognition against known exception types, CRM lookup, data-pack assembly. This is a real automation opportunity.

**Why S2 is not the primary target:**

1. The only automatable sub-cluster (TC-04 — classification) represents a fraction of the 12 min/case average. The resolution decisions (TC-05, TC-06, TC-07) are HUMAN_LED or HUMAN_ONLY. Automating classification alone saves perhaps 2–3 minutes per case.
2. Feasibility score is 2 because the SOP is stale and §4.3 is blank — any S2 automation built before the process is formally re-documented risks encoding undocumented workarounds.
3. TC-06 (damaged consignments) being HUMAN_ONLY is a hard constraint that covers a common case type (Artefact 1 is exactly this scenario). Building an S2 agent that stops at classification and escalates damage cases to humans is correct but requires the escalation pathway to be formally defined first.

**Relationship between S1 and S2:** The ETA agent (S1) is a prerequisite for S2 confidence. If the S1 agent builds stakeholder trust and demonstrates that escalation triggers work correctly, S2 classification automation becomes politically viable. Build order: S1 first, S2 intake-only in Wave 2.

### Why S4 (billing disputes) is not the primary target despite highest per-case value:

Aurum's batch-only, no-write constraint is a structural ceiling. Even the highest-value dispute resolution pathway (TC-11, fuel surcharge) cannot be resolved by the agent. Pattern analysis (TC-14) is valuable and buildable — but it is a decision-support tool for humans, not an automation. S4 is the right domain for a human-augmentation play, not an automation-first play. Building S4 agent tooling is correct but not the primary build target.

### Why S3 (dispatch adjustments) is not the primary target:

Dispatch console has no confirmed API. Routing decisions are safety-consequential. All clusters are HUMAN_ONLY. There is no near-term automation path. Build S3 agent support only after dispatch console vendor API is confirmed and a safety/compliance review is completed.

---

## 4. Sensitivity Check

### If volume assumptions are wrong

The 400/day ETA figure is scenario-stated. If actual measured volume is lower (say, 200/day), the Volume score for S1 drops from 5 to 4, yielding a weighted score of 3.6 — still first place. S1 retains its lead unless ETA volume falls below 100/day (score of 3), at which point the gap with S2 narrows to 0.1 points and the call becomes marginal. Given the scenario states this as the highest-volume stream, the 400/day assumption is reasonably robust.

### If value assumptions are wrong

If per-case value for ETA inquiries is lower than assumed (e.g., customers don't care enough about response speed to show a CSAT improvement), the Value score could drop from 3 to 2, yielding a weighted score of 3.6. S1 still leads. For S1 to lose the primary target position, its value score would need to drop to 1 (minimal value) while S2's feasibility improved significantly — an unlikely combination.

If billing disputes (S4) value is even higher than scored (e.g., every unresolved dispute represents £1,000+ in revenue risk), the Value score could reach 5 — but S4's Feasibility score of 2 is a hard constraint. A perfect Value score with 2 Feasibility still yields 2.8, below S1's 4.0.

### If feasibility assumptions are wrong

**Upside scenario:** Driver app GPS is confirmed to expose a real-time REST API. TC-02 (GPS-narrowed ETA) becomes buildable. S1's feasibility score rises from 4 to 5, weighted score rises to 4.2. S1 lead increases.

**Downside scenario:** CRM API is more restricted than stated (e.g., delivery status field not exposed via REST). S1 feasibility drops from 4 to 2, weighted score drops to 3.2 — tied with S2. This is the highest-sensitivity assumption. Discovery Q1 (driver app API) and CRM API schema confirmation are the highest-priority feasibility checks.

---

## 5. Risks of Wrong Target Choice

### Risk 1 — Choosing S3 (dispatch) prematurely

**Scenario:** Pressure from CEO or COO to automate the high-time-per-case stream (S3, 18 min/case) leads to a premature S3 build before dispatch console API is confirmed.

**Consequence:** Build stalls on system access; or screen-scraping is implemented, creating a fragile integration that breaks on console updates (exact pattern as the RPA billing project that failed [SCENARIO]).

**Mitigation:** Gate S3 build on dispatch console API confirmation (discovery Q2). If API is unavailable, S3 remains human-only and is explicitly excluded from Wave 1–2 roadmap.

### Risk 2 — Choosing S4 (billing) as primary automation target

**Scenario:** High per-case value and revenue risk make S4 seem like the highest-ROI target.

**Consequence:** Build hits the Aurum constraint within weeks. Agent can read batch data but cannot resolve disputes. The £1.2M competitor saving that the CEO cited was likely in a cloud-native billing environment, not a 2008 Oracle batch system. Replicating that saving on Aurum is not achievable without replacing Aurum — a multi-year infrastructure project, not an agent project.

**Mitigation:** Explicitly frame S4 automation as "pattern analysis and case preparation" (TC-14), not dispute resolution. Set CEO/COO expectation that the Aurum constraint is the primary risk to S4 ROI. Surface Aurum modernisation as a prerequisite investment. Discovery Q7 should explore Aurum replacement timeline.

### Risk 3 — Building S1 ETA agent without GPS integration plan

**Scenario:** S1 agent is built for TC-01 (4-hour window, no GPS narrowing). Customers repeatedly ask for tighter windows. Agent escalates to human every time. Agent's value is perceived as low because the root cause (GPS gap) is not addressed.

**Consequence:** Stakeholder perception that "the agent doesn't really help" — replicating the 2024 chatbot disappointment.

**Mitigation:** Be explicit in the business case that Wave 1 (TC-01) handles the 4-hour window case and escalates GPS requests. Frame TC-02 (GPS-narrowed ETA) as Wave 2, gated on driver app API confirmation. Set correct expectations before deployment.

---

## 6. Handoff to Agent Purpose Document

**Primary target scope anchor:** S1 — ETA inquiries, specifically TC-01 (standard ETA lookup and response, 4-hour window from CRM). TC-02 (GPS-narrowed) is a Wave 2 feature, gated.

**Boundary constraints for artifact 04:**

1. Agent only queries CRM and, in Wave 2, the confirmed driver app GPS API. It does not query the dispatch console.
2. Agent does not reply directly to customers autonomously in Wave 1 — it prepares a response for agent review (AGENT_LED_WITH_OVERSIGHT).
3. Agent does not make routing decisions or modify dispatch assignments under any circumstances.
4. GPS integration gap must be clearly stated as a non-goal for Wave 1 and a confirmed prerequisite for Wave 2 — not silently assumed.
5. Any case that is not a standard ETA inquiry (delivery failed, damaged consignment, route exception) escalates to human immediately — agent does not attempt resolution outside TC-01 scope.
