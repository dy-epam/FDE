# 02 — Delegation Suitability Matrix
# Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Source material: scenario-input.md, 01-cognitive-load-map.md
> Author: ATX Stage 2 synthesis

---

## 1. Method and Scoring Scale

**Five scoring dimensions (1 = low, 5 = high):**

| Dimension | Low score (1) means... | High score (5) means... |
|-----------|----------------------|------------------------|
| Rule clarity | Highly ambiguous; no documented rules; expert judgment required | Fully codified; deterministic; no judgment required |
| Exception volatility | Highly stable; exceptions rare and predictable | Highly volatile; exceptions frequent and unpredictable |
| Risk / compliance sensitivity | Low consequence if wrong; easily caught | High consequence; regulatory/safety/financial exposure |
| Data / system readiness | Required data missing, stale, or inaccessible in real-time | All data available in real-time via confirmed API |
| Reversibility | Permanent or very difficult to reverse | Fully reversible at any point |

**Delegation archetypes:**

- `FULLY_AGENTIC` — agent acts and notifies; no per-case human approval required
- `AGENT_LED_WITH_OVERSIGHT` — agent acts; human reviews asynchronously; human can override
- `HUMAN_LED_WITH_AGENT_SUPPORT` — human decides; agent assembles data, drafts, and flags
- `HUMAN_ONLY` — agent has no safe role; human-only execution

**Archetype eligibility rule:** FULLY_AGENTIC requires Rule clarity ≥4, Exception volatility ≤2, Risk/compliance ≤2, Data/system readiness ≥4, Reversibility ≥4. Any single score outside this envelope requires a human in the loop. No cluster in this function currently meets FULLY_AGENTIC criteria — see §5 anti-pattern check.

---

## 2. Delegation Suitability Matrix

| Cluster ID | Task cluster | Rule clarity | Exception volatility | Risk/compliance | Data/system readiness | Reversibility | Archetype |
|------------|-------------|:---:|:---:|:---:|:---:|:---:|-----------|
| TC-01 | Standard ETA lookup and response (4-hr window) | 5 | 2 | 2 | 4 | 5 | `AGENT_LED_WITH_OVERSIGHT` |
| TC-02 | GPS-narrowed ETA (driver app data required) | 4 | 3 | 2 | 2 | 4 | `HUMAN_LED_WITH_AGENT_SUPPORT` |
| TC-03 | ETA exception handling (failed/diverted/not dispatched) | 2 | 4 | 3 | 2 | 3 | `HUMAN_LED_WITH_AGENT_SUPPORT` |
| TC-04 | Delivery exception intake and classification | 3 | 3 | 2 | 3 | 4 | `AGENT_LED_WITH_OVERSIGHT` |
| TC-05 | Exception resolution — refused delivery, standard | 2 | 3 | 3 | 2 | 3 | `HUMAN_LED_WITH_AGENT_SUPPORT` |
| TC-06 | Exception resolution — damaged consignment (§4.3 blank) | 1 | 4 | 4 | 2 | 2 | `HUMAN_ONLY` |
| TC-07 | High-value consignment escalation (>£500) | 3 | 3 | 5 | 2 | 2 | `HUMAN_ONLY` |
| TC-08 | Dispatch adjustment — route change / diversion | 1 | 5 | 5 | 1 | 1 | `HUMAN_ONLY` |
| TC-09 | Driver swap and vehicle assignment | 1 | 4 | 5 | 1 | 1 | `HUMAN_ONLY` |
| TC-10 | Billing dispute intake and triage | 3 | 2 | 3 | 3 | 4 | `AGENT_LED_WITH_OVERSIGHT` |
| TC-11 | Billing dispute resolution — fuel surcharge | 1 | 3 | 4 | 2 | 1 | `HUMAN_LED_WITH_AGENT_SUPPORT` |
| TC-12 | Billing dispute resolution — redelivery / dim weight | 2 | 3 | 3 | 2 | 2 | `HUMAN_LED_WITH_AGENT_SUPPORT` |
| TC-13 | Goodwill credit application | 1 | 3 | 5 | 2 | 1 | `HUMAN_ONLY` |
| TC-14 | Aurum batch pattern analysis (read-only) | 5 | 1 | 2 | 4 | 5 | `AGENT_LED_WITH_OVERSIGHT` |

---

## 3. Delegation Boundary Notes

**TC-01 → TC-02 boundary:** TC-01 (standard ETA, 4-hour window, CRM-only) is AGENT_LED_WITH_OVERSIGHT. If the customer requests a tighter ETA, the case crosses into TC-02, which requires GPS data from the driver app. TC-02 is HUMAN_LED_WITH_AGENT_SUPPORT until driver app GPS is confirmed accessible via internal API. The agent must detect the boundary condition (customer says "can you be more specific?") and hand off rather than attempt to fabricate a narrower estimate.

**TC-04 → TC-05/TC-06/TC-07 boundary:** TC-04 (exception intake/classification) is AGENT_LED_WITH_OVERSIGHT. Once classified, the resolution step is always a lower archetype. The agent classifies and packages; a human resolves. Specifically: classification as "damaged consignment" triggers TC-06 (HUMAN_ONLY) immediately — no agent resolution attempt.

**TC-10 → TC-11/TC-12/TC-13 boundary:** TC-10 (dispute intake/triage) is AGENT_LED_WITH_OVERSIGHT. Once a dispute type is identified, the resolution cluster is HUMAN_LED_WITH_AGENT_SUPPORT at best. Any action that involves a credit (TC-13) is HUMAN_ONLY. The agent must not take any action that implies a resolution outcome; its role in TC-10 ends at "here is everything relevant, here is the dispute type, here is the customer's dispute history."

**TC-14 scope boundary:** TC-14 (Aurum batch pattern analysis) is AGENT_LED_WITH_OVERSIGHT for the analytical output — but it feeds TC-13 (HUMAN_ONLY) for any action taken. Pattern analysis results are surfaced to humans for decision; the agent does not conclude "therefore apply a credit."

**Billing disputes: HUMAN_LED_WITH_AGENT_SUPPORT at best.** Aurum is read-only batch export with no real-time write capability [SCENARIO]. No agent can resolve a billing dispute without human action in Aurum. The agent's ceiling in S4 is assembling the evidence package and flagging patterns. Resolution ownership is permanently human-side until Aurum is replaced or a write API is confirmed.

---

## 4. Anti-Pattern Check — Why Not Everything Is Fully Agentic

This check is a required gate. The absence of FULLY_AGENTIC clusters is an honest assessment, not a design failure.

**Five structural reasons no cluster reaches FULLY_AGENTIC:**

**Reason 1 — Aurum write constraint is structural, not a gap to be closed in short-term build.**
Aurum Billing has no real-time API, no webhook, and no write capability. Invoice modification requires a manual support ticket with 48h turnaround. Schema changes happen quarterly without notice [SCENARIO]. Any cluster that requires billing state modification or resolution cannot be automated above HUMAN_LED. This is a fundamental architectural constraint of the legacy system, not an integration problem solvable by the project team.

**Reason 2 — The SOP is not a usable ruleset for S2 automation.**
SOP v2.3 references DispatchHub (retired October 2024). §4.3 (damaged consignments) is blank. An automated system that follows the SOP would execute steps against a decommissioned system and have no rule for the most common exception type. Encoding a fictional ruleset as automated logic is not automation — it is a reliability liability. Exception resolution clusters (TC-05, TC-06) cannot be automated until the lived process is formally documented and approved.

**Reason 3 — Dispatch console has no confirmed API surface.**
TC-08 and TC-09 require reading and writing dispatch state. The dispatch console is a Java desktop application on Citrix — essentially non-programmable without a vendor-supplied API that is not confirmed to exist [SCENARIO]. FULLY_AGENTIC dispatch work is not achievable until this is resolved.

**Reason 4 — Safety and regulatory exposure disqualify autonomous dispatch decisions.**
TC-08 (route changes) and TC-09 (driver swaps) affect driver working hours compliance, vehicle load safety, and customer SLA commitments. These are not just operationally sensitive — they carry regulatory consequences. No responsible design makes autonomous decisions in this space without a formal safety and compliance review, which is a prerequisite activity not covered in this specification cycle.

**Reason 5 — Stakeholder risk profile requires a trust-building phase.**
Two prior automation initiatives have failed (2024 chatbot, RPA billing reconciliation) [SCENARIO]. Sarah Whitmore is sceptical and the organisation's risk appetite for autonomous agent action is low. Even TC-01 — the highest-readiness cluster — is positioned at AGENT_LED_WITH_OVERSIGHT rather than FULLY_AGENTIC because deploying customer-facing autonomous responses before trust is established would replicate the failure pattern. Supervised operation for an initial period is a design choice, not a gap.

---

## 5. Escalation Triggers

| Trigger ID | Trigger | Affected cluster(s) | Escalation owner | Required action | Urgency |
|------------|---------|-------------------|-----------------|-----------------|---------|
| ET-01 | Agent cannot classify exception type with confidence (TC-04 reaches "unknown" type) | TC-04 | Dispatcher on duty | Human takes over classification and resolution; agent logs unclassified case | Immediate |
| ET-02 | CRM delivery status is non-standard (failed, diverted, cancelled) at TC-01 intake | TC-01 | Customer Ops team lead | Route to TC-03 (HUMAN_LED); agent provides pre-filled data pack | Same shift |
| ET-03 | Customer confirms damage or raises damage claim during ETA inquiry (TC-01 or TC-02) | TC-01/TC-02 | Dispatcher + Customer Ops agent | Initiate S2 exception case; flag for duty dispatcher; do not respond with ETA estimate | Immediate |
| ET-04 | Exception classified as damaged consignment (TC-04 → TC-06) | TC-06 | Duty dispatcher (escalate to Duty Manager if >£500) | Human-only resolution; no agent involvement in damage decision; §4.3 blank means no rule to apply | Immediate |
| ET-05 | Consignment value confirmed >£500 in CRM or billing record | TC-07 | Duty Manager (via dispatch console) | Duty Manager must be contacted directly; agent provides consignment summary only | Immediate |
| ET-06 | Dispatch console system unavailable or unresponsive during TC-08/TC-09 | TC-08/TC-09 | Depot Operations Manager | Manual dispatch decision protocol; agent has no fallback role | Immediate |
| ET-07 | Billing dispute involves customer with 3+ open disputes (repeat pattern detected) | TC-10/TC-11/TC-12 | Account manager + COO | Pattern-flag report surfaced to COO; dispute resolution continues under elevated scrutiny | Same business day |
| ET-08 | Credit application request reaches agent interface (any cluster) | TC-13 | Team lead or manager | No agent action; escalate to named human with credit authority; log escalation | Immediate |
| ET-09 | Aurum batch file missing or schema has changed (TC-14 parse failure) | TC-14 | Aurum support team + IT | Log schema change incident; switch to prior-day data with staleness flag; notify COO of data gap | Same business day |
| ET-10 | Agent output contradicts a data point the human agent has direct knowledge of | All | Customer Ops team lead | Human judgment overrides agent output; agent logs override event; team lead reviews pattern if >3 overrides/week | Per occurrence |

---

## 6. Open Assumptions

| Assumption | Tag | Impact if wrong | Required confirmation |
|-----------|-----|----------------|----------------------|
| CRM (Salesforce) REST API exposes delivery status and route assignment in real-time | [SCENARIO] | TC-01 data readiness score drops from 4 to 2; archetype downgrades to HUMAN_LED | Confirm CRM field dictionary and API availability |
| Driver app GPS is NOT currently in CRM (basis for TC-02 archetype) | [SCENARIO — Artefact 3] | If GPS were already in CRM, TC-02 archetype upgrades to AGENT_LED_WITH_OVERSIGHT | Confirm driver app API exposure — discovery Q1 |
| Dispatch console truly has no vendor API (basis for TC-08/TC-09 HUMAN_ONLY) | [INFERRED] | If a vendor API exists, TC-08 could move to HUMAN_LED_WITH_AGENT_SUPPORT | Discovery Q2 |
| No credit authority levels are formally documented (basis for TC-13 HUMAN_ONLY) | [INFERRED] | If levels exist, TC-13 could move to HUMAN_LED_WITH_AGENT_SUPPORT for low-value credits | Discovery Q3 |
| Sandra's dual ACCT_MGR + dispute handler role is an unreviewed governance gap | [INFERRED] | If this is known and accepted, governance risk is managed; if unknown, it is an active risk | Discovery Q6 |
