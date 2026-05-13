# 06 — Discovery Questions for Sarah Whitmore (COO)
# Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Stakeholder: Sarah Whitmore, COO, Apex Distribution Ltd
> Source material: scenario-input.md, artifacts 01–05
> Author: ATX Stage 6 synthesis

---

## Framing Note

These questions are not generic discovery prompts. Each one would, if answered differently from the default assumption, change a specific design decision in the specification. Questions are ordered by the impact of the wrong default assumption being baked into the design.

---

## 1. Prioritised Questions

### Q1 — Driver App GPS API (Make-or-Break for ETA Automation)

**Question:** Does the driver app expose real-time GPS location and delivery status to internal server-side services via a REST API? Specifically: is there an internal endpoint (not just what drivers see on their screen) that a backend service could query to get the current location of driver X on route Y, right now, not last night's batch?

**Why it matters:** This is the single highest-impact design gate in the entire specification. The scenario confirms GPS data exists in the driver app and that it is NOT currently piped to the CRM (Artefact 3: agent had to call dispatch to get a GPS location). The ETA agent's highest-value feature — narrowing a 4-hour window to a 1–2 hour estimate — depends entirely on real-time GPS access. Without it, the Wave 1 agent delivers the 4-hour system window only, which customers have already indicated is insufficient (Artefact 3).

**Which design decision changes:** Wave 2 scope (A6, A7 in artifact 04 activity catalog), TC-02 archetype (currently HUMAN_LED_WITH_AGENT_SUPPORT, upgrades to AGENT_LED_WITH_OVERSIGHT if GPS is available), and the S1 value score in artifact 03 (rises from 3 to 4 if GPS is accessible, weighted score rises to 4.4).

**Expected answer range:**

| Answer | Design consequence |
|--------|-------------------|
| Yes — internal REST API exists with GPS and delivery status endpoints | TC-02 is buildable; GPS integration is Wave 2; integration design can begin immediately; timeline depends on endpoint documentation |
| Yes — API exists but GPS is only exposed as a batch or near-real-time feed (e.g., 5-min polling) | TC-02 is partially buildable; estimates are still possible but with explicit staleness caveat; ET-03 threshold adjusts |
| API exists but requires re-architecture to expose GPS to external services | Wave 2 requires Engineering investment; timeline is 3–6 months; Wave 1 only |
| No internal API — driver app is iOS/Android only with no server-side query capability | Wave 2 GPS feature is not buildable without a development project; Wave 1 only indefinitely; this is the worst-case answer |

**Default assumption if unanswered:** GPS integration is blocked. Agent delivers 4-hour window only in Wave 1. TC-02 remains HUMAN_LED_WITH_AGENT_SUPPORT. No GPS estimate is generated.

---

### Q2 — Dispatch Console API Surface

**Question:** The dispatch console is a Java desktop application deployed via Citrix. Is there a vendor-supplied REST API or database API for this system that backend services can call directly — not screen-scraping, but a proper API? What is the vendor name and the support contract status?

**Why it matters:** The dispatch console is the operational hub for delivery exceptions (S2) and all dispatch adjustments (S3). Any agent support for these streams depends on whether we can read route state, driver state, and exception status from the console — or whether we're limited to what gets synced to CRM. Currently: TC-08 and TC-09 are HUMAN_ONLY, and S2 exception resolution is HUMAN_LED, specifically because the dispatch console API is unconfirmed. If a vendor API exists, TC-08 moves from HUMAN_ONLY to at least HUMAN_LED_WITH_AGENT_SUPPORT, unlocking the 5,400 hr/year S3 burden as a partial automation target.

The RPA project that failed [SCENARIO] very likely attempted to interact with the dispatch console via screen-scraping. Knowing whether a proper API exists would explain the RPA failure and determine whether a different approach (API-first) is viable.

**Which design decision changes:** TC-08 and TC-09 archetypes (artifact 02 §4); S3 feasibility score in artifact 03 (currently 1 — would rise to 3 if vendor API confirmed); S3's exclusion from the near-term roadmap.

**Expected answer range:**

| Answer | Design consequence |
|--------|-------------------|
| Yes — vendor REST API available, documented, supported | S3 agent support is buildable in Wave 3; TC-08/TC-09 can move to HUMAN_LED_WITH_AGENT_SUPPORT pending safety/compliance review |
| Vendor API exists but is poorly documented or on legacy SOAP/file protocol | S3 integration is high-effort; HUMAN_ONLY posture maintained for Wave 1–2; evaluate in Wave 3 |
| No vendor API — the only programmatic access is database direct or screen-scraping | S3 remains HUMAN_ONLY; never attempt screen-scraping; identify as infrastructure gap in the 3-year roadmap |
| We don't know / the vendor has gone out of business / support contract lapsed | Dispatch console replacement should be flagged as a strategic risk to Sarah and the CEO |

**Default assumption if unanswered:** Dispatch console has no accessible API. TC-08/TC-09 remain HUMAN_ONLY. S3 excluded from all waves.

---

### Q3 — Credit Authority Levels and Approval Thresholds

**Question:** When a Customer Ops agent wants to apply a goodwill credit to resolve a billing dispute, what is the maximum credit amount they can apply without manager sign-off? Is this policy written down anywhere? And specifically: does Sandra have a credit authority limit, or can she apply any amount via manual override?

**Why it matters:** The specification has identified that Sandra applied a £170 goodwill credit with no AUDIT_REF (Artefact 2/5). The credits system (APEX_CREDITS) has an AUDIT_REF field, but it was bypassed. This is not just a governance anomaly — it is the current operational reality for billing dispute resolution. There is no documented credit authority level in the scenario materials. Until authority levels are formally defined, TC-13 (goodwill credit application) cannot be automated or even structured as HUMAN_LED_WITH_AGENT_SUPPORT, because the agent would need to know: "can this agent apply a £170 credit, or does it need a manager?" Without the policy, the agent cannot enforce the right boundary.

Additionally: the unaudited credit practice creates revenue leakage risk. An agent that detects and flags unaudited credits (from TC-14 pattern analysis) would surface this risk to the COO — but Sarah needs to know this is a current issue, not a hypothetical.

**Which design decision changes:** TC-13 archetype (artifact 02 §4) — from HUMAN_ONLY to potentially HUMAN_LED_WITH_AGENT_SUPPORT for credits below a defined threshold if policy is formalised. Gap G7 in artifact 05.

**Expected answer range:**

| Answer | Design consequence |
|--------|-------------------|
| Formal policy exists: credits up to £X can be applied by agent; £X–£Y requires team lead; >£Y requires Finance | TC-13 can become HUMAN_LED_WITH_AGENT_SUPPORT for sub-threshold amounts; agent enforces the threshold and routes above-threshold to correct approver |
| No formal policy — it's done by feel / at agent discretion | Policy definition is a prerequisite for any S4 resolution automation; flag to Sarah as a governance gap that must be closed before build |
| Only managers can apply credits (agents should not be doing this) | Sandra's credits are a governance violation that Sarah is unaware of; flag immediately; TC-13 remains HUMAN_ONLY by policy |
| Credits are applied via a formal Aurum support ticket; the goodwill workaround is not authorised | Entire current billing dispute workaround is unauthorised; fundamental process redesign required before any automation |

**Default assumption if unanswered:** No formal credit policy exists. TC-13 remains HUMAN_ONLY. Agent design flags all unapproved credit activity for review without taking any credit action.

---

### Q4 — Damaged Consignment Process (§4.3 TBD)

**Question:** SOP v2.3 Section 4.3 — Damaged Consignments — is marked "TBD pending review of insurance protocol" with no further content. This section has apparently been blank since at least October 2023. Who currently has decision authority for damaged consignment cases? What is the actual process that dispatchers follow today when a driver reports a damaged delivery — and has anyone documented it?

**Why it matters:** Damaged consignments sit at the intersection of the two highest-burden streams: S2 (delivery exceptions, 12 min/case) and S4 (billing disputes — Hayes & Sons' FUEL_SURCH_DAMAGE disputes are the direct downstream consequence of Mark Petrov's scenario in Artefact 1). With no documented process and no decision authority, TC-06 (damaged consignment handling) is HUMAN_ONLY not by choice but by policy vacuum. An agent cannot support a process that doesn't formally exist. Worse: if we build any automation that touches damage decisions without this being defined, we're encoding an improvised process — a liability.

The fact that §4.3 has been TBD since 2023 while damaged consignment cases continue to generate billing disputes suggests either (a) there is a stable informal practice that has never been written down, or (b) each dispatcher makes independent judgments and there is meaningful variance in outcomes. Either way, this is a design prerequisite.

**Which design decision changes:** TC-06 archetype (artifact 02) — currently HUMAN_ONLY; the pre-condition for any change is this policy definition. BP-4 in artifact 01. Gap G8 in artifact 05.

**Expected answer range:**

| Answer | Design consequence |
|--------|-------------------|
| There is a stable informal practice: dispatchers follow an unwritten rule that is consistent | Document the rule; formalise §4.3; then TC-06 can move to HUMAN_LED_WITH_AGENT_SUPPORT in Wave 3 |
| Dispatchers use independent judgment case by case with no consistency | Policy design is required before any automation; flag as an operational governance gap to Sarah |
| The decision authority sits with the Duty Manager for all damage cases | §4.3 can be formally defined as "always escalate to Duty Manager"; TC-06 stays HUMAN_ONLY but escalation path is now defined and automatable as a notification |
| Insurance protocol review is still pending — this is a known gap | Actively blocking S2 exception resolution automation; ask Sarah who owns the insurance protocol review and what the timeline is |

**Default assumption if unanswered:** TC-06 remains HUMAN_ONLY. All damaged consignment cases escalate to Duty Manager immediately. No agent involvement in damage decisions.

---

### Q5 — Prior Automation Failures: Root Causes

**Question:** The 2024 customer chatbot and the RPA billing reconciliation project both failed. Can you tell us specifically what happened with each? For the chatbot: what did customers complain about — was it the tone, the lack of handover to humans, incorrect answers, or something else? For the RPA project: when Aurum's schema changed, how long did the RPA stay broken before it was fixed, and how many times did it break?

**Why it matters:** Sarah's scepticism about chatbots and consultants is directly shaped by these failures [SCENARIO]. Understanding the exact failure mode of each project is the most important input to avoiding the same failure this time. If the chatbot failed because it gave wrong answers without escalating, the ETA agent's design (no autonomous customer response; human-approved sends) directly addresses that failure. If the RPA failed because of brittle Aurum schema parsing, the TC-14 batch analysis design (defensive parsing with schema validation and mismatch alerts) directly addresses that failure. But if the failures had different root causes, the mitigations need to be different.

This question also calibrates Sarah's trust threshold. If the chatbot delivered only 50% correct answers before customers gave up, a 90% correct ETA lookup rate might feel insufficient. Understanding the bar that was previously failed helps set the bar that needs to be passed.

**Which design decision changes:** Wave 1 launch criteria (what accuracy/confidence threshold is acceptable before going live); the supervised-first posture (is AGENT_LED_WITH_OVERSIGHT sufficient or does Sarah need HUMAN_LED_WITH_AGENT_SUPPORT initially); and the framing of the stakeholder commitment required for Wave 1.

**Expected answer range:** Any specific answer improves the design. The worst outcome is "I don't really know what went wrong" — which signals that the failure post-mortems were not completed, and that the same failure modes may recur.

**Default assumption if unanswered:** Prior failures were (a) chatbot: no escalation path, customers hit dead ends; (b) RPA: brittle schema parsing broke on quarterly Aurum changes. Both are addressed in current design. Escalation triggers are hard constraints; Aurum parsing is schema-validated. No further mitigation added unless specific failure modes are surfaced.

---

### Q6 — Sandra's Dual Role: Governance Awareness

**Question:** Sandra — the agent you mentioned by name in the billing dispute thread — appears in the data as both the Account Manager for Hayes & Sons and Severn Wholesale AND the primary handler of their billing disputes. Is this role structure intentional? Were you aware that she is applying goodwill credits to accounts she herself manages?

**Why it matters:** The APEX_CUSTOMER_MASTER data shows U-0089 (Sandra) as ACCT_MGR for C-04451 (Hayes & Sons) and C-07334 (Severn Wholesale) [SCENARIO — Artefact 5]. The APEX_DISPUTES_OPEN data shows Sandra is the assigned handler for all three of Hayes & Sons' open disputes [SCENARIO]. The APEX_CREDITS data shows Sandra applying GOODWILL credits under her own user ID with no confirmed AUDIT_REF governance. This is a potential conflict-of-interest: the account manager and the dispute resolver are the same person.

This matters for the agent design because: (a) if Sarah is unaware, this is an active governance risk that the AI project would expose (by surfacing APEX_CREDITS anomalies); and (b) the design of TC-13 (credit application) must explicitly address role-separation as a non-negotiable control — the agent surfacing credits to the same person who manages the account is not a safe architecture.

**Which design decision changes:** TC-13 archetype governance controls (artifact 02 §4); APEX_CREDITS anomaly detection scope in TC-14 (should it flag same-person ACCT_MGR + APPROVER_ID cases?); Gap G9 in artifact 05.

**Expected answer range:**

| Answer | Design consequence |
|--------|-------------------|
| Yes, I'm aware — it's a small team, everyone wears multiple hats | Note as known governance risk; design TC-14 to flag same-person credits for team lead review rather than escalating to COO; escalate only if credit amount exceeds threshold |
| I wasn't aware that she's applying credits to her own accounts | This is an active governance gap; recommend immediate operational review; TC-13 must include role-separation control: credit applicant ≠ ACCT_MGR for that account |
| Sandra doesn't have credit authority — she shouldn't be doing this at all | Governance violation; escalate to Finance; TC-13 design must enforce role check before any credit-adjacent action |

**Default assumption if unanswered:** Role conflict is assumed to be a known but unmanaged governance gap. TC-14 flags same-person ACCT_MGR + APPROVER_ID combinations for team lead review. TC-13 includes role-separation check in any future credit workflow design.

---

### Q7 — Aurum Billing: Modernisation Plans and Support Capacity

**Question:** Aurum Billing has been in place since 2008. The schema changes quarterly without notice, there's no real-time API, and the support team takes 48 hours to process invoice modifications. Two questions: (1) Is there any plan — budget-approved or under consideration — to replace or modernise Aurum in the next 2–3 years? And (2) What is the Aurum support team's current ticket volume and realistic turnaround for schema questions — is 48 hours a consistent SLA or sometimes longer?

**Why it matters:** The Aurum constraint is the single largest ceiling on automation ambition in S4 (billing disputes). If Aurum replacement is on the roadmap, the right design for S4 is a lightweight interim-state solution that bridges to the future state without over-investing in Aurum integration. If Aurum is permanent, the design must assume batch-only, no-write constraints indefinitely, and the £1.2M competitor saving the CEO cited is not achievable in the billing stream without replacing Aurum.

The 48h ticket turnaround is also a customer experience constraint: a customer with an urgent billing dispute cannot be resolved in less than 48h because of this SLA. If the actual turnaround is sometimes 5+ days, that is a material customer satisfaction risk that the agent design should surface.

**Which design decision changes:** S4 long-term roadmap viability; the framing of TC-14 (pattern analysis) as either an interim tool or the permanent S4 automation ceiling; the CEO-level business case narrative.

**Expected answer range:**

| Answer | Design consequence |
|--------|-------------------|
| Aurum replacement is approved and targeted for 18–24 months | Design S4 agent tooling as an interim bridge; invest lightly in Aurum integration; primary energy goes to ETA + exception streams |
| Aurum replacement is on a wishlist but not funded | S4 automation ceiling is permanent in planning horizon; set CEO expectations accordingly; TC-14 pattern analysis is the best achievable outcome |
| No Aurum modernisation plans — it just works | S4 design must be permanently Aurum-constrained; document this as a strategic risk for the COO |
| 48h SLA is aspirational — actual turnaround is 3–5 business days | Material impact on S4 case resolution time; recommend surfacing this to Finance and Aurum vendor |

**Default assumption if unanswered:** Aurum is permanent infrastructure. S4 automation ceiling is TC-14 (pattern analysis, read-only). No S4 resolution automation is designed. CEO framing is: "AI will identify and surface billing anomalies; resolution speed is constrained by Aurum's architecture, not the AI design."

---

## 2. Delegation Boundary Deep-Dive Questions

These questions are secondary to Q1–Q7 but would sharpen the delegation matrix if answered.

**Q8 — Customer consent for automated responses:**
Does Apex have a stated policy on automated or AI-assisted customer communications? Is there any legal or regulatory requirement (UK Consumer Duty, GDPR) that customers must be informed when a response is AI-assisted rather than human-authored?

- **If consent/disclosure required:** Response templates must include a disclosure statement; agent posture is permanently HUMAN_LED_WITH_AGENT_SUPPORT for customer-facing communications regardless of confidence score.
- **If no current policy:** Recommend establishing one before Wave 1 deployment; default assumption is to disclose AI assistance in response template metadata (not necessarily visible to customer, but logged).

**Q9 — Out-of-hours coverage:**
ETA inquiries happen 7 days/week across delivery hours. Does the Customer Ops team operate out-of-hours? If yes, is there a reduced team? If not, how are ETA inquiries handled outside business hours?

- **If out-of-hours operation exists:** ETA agent has value 7 days/week; Wave 1 deployment should cover extended hours.
- **If no out-of-hours coverage:** ETA inquiries outside hours go unanswered; agent could provide an automated "outside hours" response for after-hours inquiries, freeing Wave 1 scope.

---

## 3. 10-Minute Live Clarification Round — Top 5

If Sarah Whitmore is available for only 10 minutes, ask these five questions in this order. Each answer unblocks a specific design gate.

1. **Q1 (driver app GPS):** "Does your driver app have an internal API that a backend system could query to get a driver's current GPS location right now — not just what drivers see on the screen, but something our systems could call?"

2. **Q3 (credit authority):** "When a customer ops agent applies a goodwill credit to a customer's account — like the £170 credit Sandra applied last week — is there a written policy saying how much they can apply before needing manager sign-off?"

3. **Q5 (prior failures):** "The 2024 chatbot — what specifically were customers complaining about? Were they getting wrong answers? Or was it something else?"

4. **Q4 (§4.3):** "SOP Section 4.3 on damaged consignments has been TBD since 2023. Who actually makes those decisions day to day — is there an unwritten rule or is it dispatcher judgment each time?"

5. **Q7 (Aurum replacement):** "Is there any plan to replace Aurum Billing in the next couple of years? The batch-only architecture is the main constraint on what we can automate in billing disputes."

---

## 4. Questions Intentionally Excluded as Too Generic

The following questions were considered and excluded because they do not change specific design decisions — they are standard discovery questions that any consultant would ask, but answering them would not alter an archetype, a system dependency, or a build decision:

- "What does success look like for you?" — useful for stakeholder alignment but not design-sensitive
- "How do your agents feel about AI?" — useful for change management but not a design gate
- "What are your peak volume periods?" — useful for capacity planning but does not change any archetype or system dependency
- "Do you have an IT roadmap?" — too broad; replaced by Q2 (dispatch console) and Q7 (Aurum replacement) which are the specific IT questions that matter
- "How do you measure customer satisfaction currently?" — useful baseline data but does not change a design decision in this specification
