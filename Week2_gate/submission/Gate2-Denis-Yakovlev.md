# 01 — Cognitive Load Map
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Source material: scenario-input.md (artefacts 1–5, analytical observations)
> Author: ATX Stage 1 synthesis

---

## 1. Scenario Framing

- **Scenario ID/name:** G2 — Apex Distribution Customer Operations
- **Organisation:** Apex Distribution Ltd, Birmingham, UK. Regional carrier, Midlands/South/East England. 800 employees, 180 vehicles, ~3,500 deliveries/day (B2B and DTC).
- **Function in scope:** 35-person Customer Operations team. Four interlocking work streams.
- **Scope note:** This map covers Customer Operations agent work only. Transport planning, driver management, and warehouse operations are out of scope.
- **Critical context:** COO (Sarah Whitmore) wants to introduce AI after two prior failed automation projects — a 2024 customer chatbot and an RPA billing reconciliation project. The design must account for stakeholder scepticism and a broken prior experience with automation. [SCENARIO]

---

## 2. Work Streams (exactly 4)

| ID | Stream name | Volume/day | Avg time/case | Annual burden (hrs) | Primary character |
|----|-------------|-----------|--------------|---------------------|-------------------|
| S1 | ETA inquiries | ~400 | 4 min | ~4,267 hrs | High volume; mostly lookup-and-respond; GPS gap is structural constraint |
| S2 | Delivery exceptions | ~180 | 12 min | ~7,200 hrs | High judgment; dispatcher discretion; SOP critically stale |
| S3 | Dispatch adjustments | ~90 | 18 min | ~5,400 hrs | Tight time pressure; safety-consequential routing decisions |
| S4 | Billing disputes | ~60 | 28 min | ~5,600 hrs | Lowest volume; highest complexity; Aurum constraint is structural blocker |

**Annual burden total [SCENARIO]:** ~22,467 hrs across 35-person team.

---

## 3. Deep Decomposition — S1: ETA Inquiries

### 3.1 Jobs to Be Done (S1)

1. **Locate the order and confirm it is active and on a route** — retrieve shipment record from CRM, confirm route assignment, confirm driver assignment.
2. **Return a delivery window to the customer** — system shows a 4-hour window (e.g., 13:00–17:00); this is the default available data. [SCENARIO — Artefact 3]
3. **Narrow the window using real-time GPS signal where available** — driver app holds GPS data, but it is not currently piped to CRM; agent must manually call dispatch to bridge the gap. [SCENARIO — Artefact 3]
4. **Handle edge cases** — order not yet out for delivery, route diverted, driver has not reached the relevant cluster, delivery already attempted and failed.
5. **Communicate the response clearly and close the case** — SMS, email, or phone depending on channel.

### 3.2 S1 Micro-Tasks Table

| Step | Micro-task | Cognitive dimension | Zone | Breakpoint risk | Evidence tag |
|------|------------|---------------------|------|-----------------|--------------|
| S1-1 | Receive ETA request; identify order number from customer message | Pattern recognition; data extraction | Routine | Low — order number usually explicit | [SCENARIO] |
| S1-2 | Look up order in CRM by order number or customer ID | System lookup; navigation | Routine | Low — CRM has REST API; deterministic result | [SCENARIO] |
| S1-3 | Confirm route and driver assignment from CRM record | Data retrieval; status check | Routine | Low for standard in-progress deliveries | [SCENARIO] |
| S1-4 | Read system-generated 4-hour delivery window | Data display reading | Routine | Low — window is system-generated | [SCENARIO] |
| S1-5 | Assess whether customer needs a tighter ETA | Customer service judgment; request parsing | Gray zone | Medium — customer explicitly asked for "more specific" in Artefact 3 | [SCENARIO] |
| S1-6 | Manually call dispatch desk to get GPS last-ping location for tighter ETA | Interruption; cross-system bridging; verbal information gathering | Gray zone | High — creates 5-min delay; depends on dispatch desk availability; GPS data exists in driver app but is not piped to CRM [SCENARIO] | [SCENARIO] |
| S1-7 | Translate GPS location + route progress into an estimated time window | Spatial reasoning; route knowledge | Gray zone | Medium — requires familiarity with routes; answer is an estimate not a confirmed time | [INFERRED] |
| S1-8 | Compose and send response to customer | Communication; channel management | Routine | Low for standard cases | [INFERRED] |
| S1-9 | Handle exceptions: order not dispatched / delivery failed / route reassigned | Exception classification; multi-system check | Judgment | High — requires cross-referencing dispatch console and CRM; outcome variable | [INFERRED] |
| S1-10 | Log case resolution in CRM | Data entry; case management | Routine | Low | [ASSUMED] |

**Zone key:** Routine = rule-governed, low variability; Gray zone = case-by-case interpretation, judgment helpful; Judgment = expert/discretionary decision required.

### 3.3 S1 Lived vs. Documented Mismatch

- **Documented process [ASSUMED]:** CRM lookup → read system window → respond. The assumed documented process treats this as a single-step lookup.
- **Lived reality [SCENARIO]:** Agent must manually call the dispatch desk to get a tighter ETA because GPS data is not surfaced to CRM. This adds a 5-minute phone call step (Artefact 3: agent tells customer "One moment, checking with dispatch" then calls back 5 minutes later with GPS location data).
- **Gap S1-A:** GPS data exists in the driver app but is not integrated into the CRM. Every ETA inquiry that requests a tighter window requires a manual inter-system phone bridge. This is the primary automation opportunity and the primary technical blocker for the ETA agent. [SCENARIO]
- **Gap S1-B:** The system provides a 4-hour window, which customers perceive as insufficient (Artefact 3). The lived expectation is that agents will narrow the window on request, but the tools do not support this natively. [SCENARIO]
- **Gap S1-C:** No documented handling procedure for ETA exceptions (failed deliveries, route diversions) was found in the SOP fragment provided. Agents handle these using experience rather than procedure. [INFERRED]

---

## 4. Deep Decomposition — S2: Delivery Exceptions

### 4.1 Jobs to Be Done (S2)

1. **Receive and classify the exception** — refused delivery, damaged consignment, missed window, unattended address, driver issue. Artefact 1 is a refused delivery + potential damage. [SCENARIO]
2. **Gather evidence from driver or site** — driver voicemail (Artefact 1) is the primary evidence channel; agent must assess whether the described situation is sufficient to make a decision.
3. **Apply the relevant SOP rule** — S2 is supposed to run by SOP v2.3, but the SOP is critically stale: it references DispatchHub (retired October 2024) and §4.3 (damaged consignments) is literally blank. [SCENARIO — Artefact 4]
4. **Exercise dispatcher discretion** — most decisions in this stream are made by dispatcher judgment, not SOP rules, because the rules are either absent or refer to a decommissioned system.
5. **Direct the driver to take an action** — return to depot, hold, re-attempt, wait for site manager, escalate to duty manager.
6. **Coordinate with Aurum/billing where consignment damage creates a billing consequence** — damaged consignments that result in disputed invoices cross over into S4 (Hayes & Sons is the live example in Artefacts 1+2). [SCENARIO]
7. **Document the outcome** — outcome must be recorded; the mechanism for this is unclear given SOP references a retired system. [INFERRED]

### 4.2 S2 Micro-Tasks Table

| Step | Micro-task | Cognitive dimension | Zone | Breakpoint risk | Evidence tag |
|------|------------|---------------------|------|-----------------|--------------|
| S2-1 | Receive exception notification (voicemail, app alert, email) | Intake; triage | Routine | Low | [SCENARIO] |
| S2-2 | Identify exception type: refused, damaged, unattended, missed window, driver issue | Classification; schema matching | Routine | Low for standard types; medium for compound cases (Artefact 1 is refused + potential damage simultaneously) | [SCENARIO] |
| S2-3 | Look up consignment in CRM/dispatch console: account, value, route, delivery history | Multi-system lookup; cross-reference | Routine | Medium — dispatch console is Java/Citrix with limited API; may require multiple system switches | [SCENARIO] |
| S2-4 | Check consignment value — is it above £500 high-value threshold requiring Duty Manager escalation? | Rule application; value lookup | Routine | Low if value is in CRM; medium if value only in Aurum batch | [SCENARIO — SOP 4.2] |
| S2-5 | Attempt to apply SOP rule — locate correct SOP section | Documentation lookup | Routine | **HIGH — SOP references decommissioned DispatchHub; §4.3 is blank; damaged consignment rule does not exist [SCENARIO — Artefact 4]** | [SCENARIO] |
| S2-6 | Fall back to dispatcher discretion where SOP is absent or stale | Expert judgment; experience-based decision | Judgment | High — outcomes depend entirely on who is handling; no documented standard for damage decisions | [SCENARIO/INFERRED] |
| S2-7 | Call back driver with decision | Communication; decision transmission | Routine | Low once decision is made; medium if driver has already left hold position | [SCENARIO] |
| S2-8 | For high-value or complex cases: escalate to Duty Manager | Escalation routing; communication | Gray zone | Medium — escalation path requires Duty Manager availability; unclear if documented | [SCENARIO — SOP 4.2] |
| S2-9 | For damaged consignments: initiate damage claim process and flag for billing consequence | Cross-stream coordination; damage documentation | Judgment | High — §4.3 is blank; no defined process; links to billing dispute (S4) if surcharge was applied | [SCENARIO — Artefact 4] |
| S2-10 | Document exception outcome and action taken | Data entry; record keeping | Routine | Medium — recording mechanism unclear since DispatchHub retired | [INFERRED] |

### 4.3 S2 Lived vs. Documented Mismatch

- **Documented process [SCENARIO]:** SOP v2.3 (Oct 2023) describes refused delivery handling via DispatchHub (§4.2). Damaged consignments (§4.3) is explicitly marked "TBD pending review of insurance protocol."
- **Lived reality [SCENARIO]:** DispatchHub was retired in October 2024 and replaced with the current Driver App. The SOP has not been updated in 18 months. Every SOP step that references DispatchHub is defunct. The real process runs via Driver App for driver communication and the dispatch console for routing decisions — but neither of these is documented in the SOP.
- **Gap S2-A — Critical:** The SOP references a decommissioned system (DispatchHub retired Oct 2024). Real exception handling runs via Driver App + dispatch console. The entire documented process is stale. Any agent design that relies on the SOP as a source of truth for exception handling rules is relying on fiction. [SCENARIO — Artefact 4, Coach footnote]
- **Gap S2-B — Critical:** §4.3 Damaged consignments has never been formally defined ("TBD pending review of insurance protocol"). This covers one of the most common and commercially consequential exception types (the Hayes & Sons case spans both Artefact 1 and Artefact 2). The entire damaged-goods workflow is improvised and undocumented. [SCENARIO — Artefact 4]
- **Gap S2-C:** Lived exception decisions are made by "dispatcher discretion" (scenario brief). This means the decision logic is in the heads of experienced dispatchers, not in any system or document. Automating S2 requires first externalising the decision rules — a policy/process definition task, not just a technical one. [SCENARIO/INFERRED]
- **Gap S2-D:** The cross-stream link between damaged consignments (S2) and billing disputes (S4) is unmanaged. Artefact 1 (Mark Petrov/Stein-Allen, leaning pallet) and Artefacts 2+5 (Hayes & Sons, fuel surcharge on damaged delivery) are the same pattern: a delivery exception generates a disputed billing charge. No documented handoff process between S2 and S4 exists. [SCENARIO/INFERRED]

---

## 5. Stream Summaries — S3 and S4

### S3: Dispatch Adjustments — Summary

- **Volume/character [SCENARIO]:** ~90/day, avg 18 min/case. Mid-route changes — additional pickups, diversions, driver swaps. Tight time pressure.
- **Cognitive demand:** Very high. Decisions are time-critical (driver is parked; route delays cascade), safety-consequential (driver hours, vehicle load, safe driving), and require real-time knowledge of route state, traffic, driver capacity, and depot rules.
- **Key dependency constraint:** Dispatch console is a Java desktop application deployed via Citrix — essentially a non-programmable system with no confirmed API surface. All dispatch adjustments are currently made via the console by a human. Automating this stream requires either a vendor API (unconfirmed) or screen-scraping (fragile). [SCENARIO/INFERRED]
- **SOP status:** Not addressed in the SOP fragment provided. Given the SOP is 18 months stale for S2, the same staleness likely applies to S3. [INFERRED]
- **Key pause points:**
  - Diversion requires checking driver hours compliance (regulatory constraint) [INFERRED]
  - Driver swap requires assessing available drivers and vehicle assignment [INFERRED]
  - Additional pickup may exceed vehicle capacity or conflict with existing route commitments [INFERRED]
- **Codifiability signal:** Low. Every dispatch adjustment is a real-time, multi-variable optimisation problem with safety and regulatory consequences. Dispatcher judgment is the current control mechanism.
- **Breakpoint:** BP-4 (time-critical dispatch decision with safety/regulatory dimension requiring human dispatcher throughout).

### S4: Billing Disputes — Summary

- **Volume/character [SCENARIO]:** ~60/day, avg 28 min/case. Customer disputes a charge — fuel surcharge, redelivery fee, dimensional weight calculation.
- **Cognitive demand:** High. Requires understanding of billing rules (Aurum surcharge tier logic), customer history, damage/delivery status, and credit authority.
- **Critical structural constraint:** Aurum Billing is a batch-only Oracle system with no real-time API, no webhook, and no write capability from any agent interface. Fuel surcharges cannot be adjusted post-generation except via a manual ticket to Aurum support (48h turnaround). Agents work around this by applying goodwill credits instead of adjusting surcharges — an undocumented workaround that bypasses the audit trail. [SCENARIO — Artefacts 2, 5]
- **Governance gap:** Sandra (U-0089) is the ACCT_MGR for Hayes & Sons and Severn Wholesale AND the handler of their billing disputes. She applies goodwill credits to accounts she manages. The £170 credit from Artefact 2 has no AUDIT_REF in APEX_CREDITS — it was applied via manual override without an audit record. [SCENARIO — Artefact 5]
- **Key pause points:**
  - Fuel surcharge dispute: Aurum cannot adjust; agent must decide on goodwill credit workaround; no documented authority level for this decision [SCENARIO]
  - Cross-stream damage link: dispute is downstream of a delivery exception that may not have been properly documented [SCENARIO]
  - Recurring pattern: C-04451 (Hayes & Sons) has 3 open disputes including 2x FUEL_SURCH_DAMAGE — pattern detection requires cross-file Aurum join [SCENARIO — Artefact 5]
- **Codifiability signal:** Low for dispute resolution (requires judgment, credit authority, Aurum constraint navigation). Medium for dispute pattern identification (deterministic cross-file analysis from batch exports is feasible). The agent can support analysis but cannot execute resolution.
- **Breakpoint:** BP-5 (billing dispute requires Aurum workaround that has no documented authority level or audit requirement).

---

## 6. Breakpoint Inventory

| BP ID | Stream | Trigger | Operational impact | Candidate mitigation |
|-------|--------|---------|-------------------|----------------------|
| BP-1 | S1 | Customer requests tighter ETA window; GPS data exists in driver app but is not in CRM | Agent must make manual phone call to dispatch, adding 5-min delay; customer receives estimate not confirmed time | Integrate driver app GPS feed into CRM (system integration work); agent queries GPS directly; confirmed ETA narrowed to ~1h window |
| BP-2 | S1 | Exception case: delivery already failed, route diverted, or order not yet dispatched | Standard ETA lookup returns stale or incorrect status; agent must cross-reference dispatch console | Agent checks CRM delivery status field first; routes to exception handler if status is non-standard; escalates to dispatcher if confirmation needed |
| BP-3 | S2 | SOP references DispatchHub (retired Oct 2024) — agent or human attempts to follow documented procedure | Process step is defunct; real process runs on different systems; agent following SOP would take wrong action | Do not use SOP as executable ruleset; externalise current lived process from dispatcher experience before any S2 automation; SOP update is pre-requisite |
| BP-4 | S2/S3 | §4.3 Damaged consignments is blank in SOP; no decision authority documented | All damaged-goods decisions are improvised; agent has no rule to apply; dispatcher discretion is the only control | Policy definition required before any automation; interim: escalate all damaged-consignment cases to duty dispatcher; document decisions to build empirical rule base |
| BP-5 | S4 | Fuel surcharge dispute: Aurum cannot adjust surcharge post-generation; agent must apply goodwill credit workaround | Workaround is undocumented, unapproved, and unaudited; Sandra's £170 credit has no AUDIT_REF [SCENARIO]; no defined credit authority level | Define credit authority levels; require AUDIT_REF for all credits; governance check on Sandra's dual role (ACCT_MGR + dispute handler for same accounts) |
| BP-6 | S4 | Recurring dispute pattern: same customer (C-04451) has 3 open disputes including 2x FUEL_SURCH_DAMAGE | Pattern is visible in Aurum batch data but requires cross-file join; no current alert or escalation trigger | Agent reads APEX_DISPUTES_OPEN + APEX_BILL_DAILY daily batch; flags repeat-dispute customers; surfaces to account manager and COO |
| BP-7 | S2/S4 | Cross-stream handoff: delivery exception (S2) generates a billing consequence (S4) with no documented handoff process | Exception is handled by dispatcher; billing team handles dispute separately; neither team knows what the other documented | Define exception-to-billing handoff protocol; exception case number should auto-link to subsequent dispute case in CRM |
| BP-8 | S3 | Dispatch adjustment requires real-time dispatch console access; console is Java/Citrix with no confirmed API | Any agent attempting to support S3 must either screen-scrape (fragile) or wait for vendor API (unconfirmed) | Confirm dispatch console vendor API availability; if unavailable, S3 remains human-only; agent role limited to information surfacing pre-decision |

---

## 7. Assumptions and Confidence Notes

| Claim | Tag | Confidence | Validation action |
|-------|-----|-----------|-------------------|
| Volume/time figures (400/day ETA, 180/day exceptions, etc.) | [SCENARIO] | High — stated in brief | Confirm with Sarah Whitmore; ask for actual logged volumes over 90-day period |
| GPS data exists in driver app in real-time | [SCENARIO] | High — stated in brief and Artefact 3 confirms agent had to call dispatch to get GPS info | Confirm driver app API exposes real-time GPS via internal REST API |
| Driver app has an internal REST API (not just end-user facing) | [INFERRED] | Medium — described as in-house iOS/Android; API assumed to exist but not confirmed | Q1 in discovery questions: confirm API existence and endpoint spec |
| Dispatch console is genuinely API-less (screen-scrape or vendor API needed) | [INFERRED] | Medium — "limited API surface" stated in brief; not zero | Q2 in discovery: confirm dispatch console vendor API status |
| SOP v2.3 has not been updated since October 2023 | [SCENARIO] | High — stated in Artefact 4 coach footnote | No validation needed; direct artefact evidence |
| DispatchHub was retired October 2024 | [SCENARIO] | High — stated in Artefact 4 coach footnote | No validation needed |
| §4.3 Damaged consignments has never been formally defined | [SCENARIO] | High — artefact shows "TBD pending review of insurance protocol" | Ask Sarah Whitmore: Q4 in discovery questions |
| Sandra's goodwill credit bypass (£170, no AUDIT_REF) is not a one-off | [INFERRED] | Medium — one confirmed case; pattern implied by dual GOODWILL credits in APEX_CREDITS for U-0089 | Cross-reference all APEX_CREDITS records without AUDIT_REF; ask Sarah if this is known |
| Sandra's role conflict (ACCT_MGR + dispute handler for same accounts) is a governance concern | [INFERRED] | High — APEX_CUSTOMER_MASTER confirms U-0089 as ACCT_MGR for C-04451 and C-07334; APEX_DISPUTES_OPEN confirms same accounts assigned to Sandra | Q6 in discovery questions |
| Annual hrs figures are calculated as volume × time × 250 working days | [INFERRED] | Medium — working-day assumption; sick days/part-time not accounted for | Verify with HR/operations baseline |

# 02 — Delegation Suitability Matrix
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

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

# 03 — Volume × Value Analysis
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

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

# 04 — Agent Purpose Document
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Target stream: S1 — ETA Inquiries
> Agent name: Apex ETA Lookup Agent
> Source material: scenario-input.md (artefacts 1–5), 01-cognitive-load-map.md, 02-delegation-suitability-matrix.md, 03-volume-value-analysis.md
> Author: ATX Stage 4 synthesis

---

## 1. Agent Purpose

### Purpose statement

The Apex ETA Lookup Agent assembles a complete, pre-formatted response pack for every inbound ETA inquiry, enabling Customer Ops agents to respond to standard "where is my delivery?" queries in under 60 seconds without manually navigating the CRM or calling the dispatch desk. The agent retrieves order status, route assignment, delivery window, and — in Wave 2 — real-time GPS location from the driver app, and delivers a ready-to-send response draft to the Customer Ops agent for review and approval. The agent does not send any communication to customers autonomously. All customer-facing responses require explicit human review and approval before dispatch.

### Target work stream

S1 — ETA Inquiries (~400 cases/day; ~4 min/case current-state; target: reduce human handling time to <60 sec for standard cases by pre-assembling all lookup data before the agent picks up the conversation).

### In-scope outcomes

1. Customer Ops agent receives a pre-populated response pack within 10 seconds of ETA inquiry arriving, containing: order status, route code, driver assignment, and the system-generated delivery window.
2. For Wave 2 (GPS integration confirmed): pack also includes driver last-known GPS location and estimated position in route sequence, enabling a narrowed 1–2 hour window instead of the 4-hour system default.
3. Escalation cases (delivery failed, route diverted, damaged consignment) are automatically detected and routed to the correct handler before the customer agent responds — eliminating the risk of giving a customer an ETA for a delivery that has already failed.
4. Every agent action and human decision is logged to a structured audit trail.
5. Response drafts always include a review-required field that must be confirmed by the human agent before the message is sent — the agent does not have a "send without review" path.

---

## 2. Scope Boundaries

### In scope

- Inbound ETA inquiry intake across channels: SMS, email, phone (agent-assisted), web chat
- CRM lookup: order number → route code → driver assignment → delivery window → delivery status
- Status classification: standard (in progress, window available), exception (failed, diverted, not dispatched, pending)
- Response draft generation: pre-formatted, channel-appropriate message with order status and delivery window
- Delivery window display: 4-hour system window from CRM (Wave 1); GPS-narrowed estimate (Wave 2, gated)
- Escalation routing: automatic detection of exception states and routing to the correct handler
- Case logging: every inquiry and its resolution outcome logged to CRM case record
- Wave 2 GPS integration: driver app GPS last-ping and route progress, if driver app API is confirmed

### Out of scope

- Sending any response to the customer without explicit human agent approval — permanently out of scope
- Making any routing decision or modifying dispatch assignments — permanently out of scope
- Accessing or modifying the dispatch console — permanently out of scope
- Handling delivery exception resolution (TC-05, TC-06, TC-07) — these are separate streams with separate archetypes
- Handling billing-related queries — any inquiry that references a charge, credit, or invoice routes to S4 handler
- Providing GPS location data in Wave 1 — this requires driver app API confirmation (blocked until discovery Q1 answered)
- Handling complaints, escalations, or high-value consignment cases (>£500) — these route to HUMAN_ONLY handlers
- Accessing Aurum Billing batch exports for any purpose in the ETA stream

### Non-goals

- Replacing the Customer Ops agent: the agent is a lookup assistant, not a customer service representative. The human agent reviews, personalises if needed, and approves every response.
- Providing real-time route optimisation or ETA predictions: the agent reports what the system says; it does not compute independent ETAs from traffic or route models.
- Guaranteeing ETA accuracy: the agent surfaces the system window and, in Wave 2, the GPS last-ping — it is explicit that these are estimates, not commitments.
- Handling the 10–15% of ETA inquiries that are exception cases: those route to human immediately; the agent's value is in the 85–90% standard cases.

---

## 3. Activity Catalog

| Activity ID | Activity | Trigger | Inputs | Output | Human touchpoint |
|-------------|----------|---------|--------|--------|------------------|
| A1 | Receive and parse ETA inquiry | New inbound message on any channel (SMS, email, web chat, phone-assist) | Raw customer message; channel identifier; customer ID or phone/email for lookup | Structured inquiry record: {channel, customer_id_candidate, order_number_candidate: extracted using format `AX-\d{3}-\d{4}` (e.g. AX-771-3344 — from scenario artefact 3); numeric references ≥8 digits accepted as fallback; if no reference detected match_confidence=0.0 and ET-01 fires immediately, inquiry_text, received_timestamp} | Human agent is notified of incoming inquiry; agent does not respond yet |
| A2 | Match customer and order in CRM | A1 completes | Inquiry record (A1); CRM REST API | Match result: {customer_id, order_id, match_confidence: float 0.0–1.0 — exact order_id match→1.0; customer_id+partial order ref→0.7; phone/email match only→0.4; no match→0.0. ET-01 fires when match_confidence<0.8 (only exact order_id match proceeds automatically), crm_status, route_code, driver_id, depot} | Human agent reviews match if confidence is below threshold (see ET-01); high-confidence matches proceed automatically |
| A3 | Retrieve delivery status and window from CRM | A2 completes with match | CRM REST API; order ID from A2 | Status record: {delivery_status, scheduled_window_start, scheduled_window_end, last_crm_update_timestamp, exception_flags: list of strings from taxonomy — exception flags: DELIVERY_FAILED, ROUTE_DIVERTED, NOT_YET_DISPATCHED, CONSIGNMENT_DAMAGED, ADDRESS_UNATTENDED, REFUSED_BY_RECIPIENT; informational flags (NOT exceptions): SIGNATURE_REQUIRED, LARGE_CONSIGNMENT, SCHEDULED_AM, SCHEDULED_PM} | None at this step — automated retrieval |
| A4 | Classify delivery status | A3 completes | Status record from A3 | Classification: STANDARD (delivery_status IN {IN_TRANSIT, SCHEDULED, OUT_FOR_DELIVERY} AND no exception flags) / EXCEPTION (delivery_status NOT IN those values OR any exception flag from taxonomy present) / PENDING_GPS (STANDARD case where customer previously requested tighter window — flag for Wave 2; Wave 1 handling: treat as STANDARD, include advisory note in A5 draft) | If EXCEPTION: immediately trigger ET-02 escalation; do not proceed to response draft |
| A5 | [Wave 1] Assemble standard response draft | A4 = STANDARD | Status record (A3); customer inquiry text (A1); approved response template library | Response draft: {draft_text, order_id, delivery_window_start, delivery_window_end, route_code, data_freshness_timestamp, BLANK: "Agent review:", BLANK: "Approved to send: YES/NO"} | **Human agent must open draft, verify content, fill "Agent review:" field, and set "Approved to send: YES" before any send action. This field is non-nullable. No send path exists without it.** |
| A6 | [Wave 2, GATED] Retrieve GPS last-ping from driver app | A4 = STANDARD AND driver app GPS API confirmed available | Driver app internal REST API; driver_id from A2 | GPS record: {driver_id, last_gps_latitude, last_gps_longitude, last_gps_timestamp, route_progress_pct_if_available} | Human agent notified if GPS data is >15 min stale (ET-03); agent flags staleness in draft |
| A7 | [Wave 2, GATED] Generate narrowed ETA estimate | A6 completes | GPS record (A6); route data from CRM (A3); delivery sequence position | Narrowed estimate: {estimated_delivery_window_start_narrow, estimated_delivery_window_end_narrow, basis: "GPS last-ping at [location] at [time]; estimated position in route"} Wave 2 algorithm (provisional): count remaining stops before target; multiply by avg_time_per_stop (provisional: 8 min/stop — confirm with dispatch); add to GPS timestamp to derive midpoint; window = midpoint ±30 min. Requires route sequence data from driver app or CRM — confirm in discovery Q1. | Human agent reviews narrowed estimate before including in response draft; agent marks estimate clearly as "estimated, not confirmed" in draft text |
| A8 | Route exception case to correct handler | A4 = EXCEPTION | Classification result (A4); order record (A2/A3); exception type | Escalation package: {exception_type, order_id, customer_id, last_known_status, route_code, consignment_value_if_available, assigned_to: Wave 1 interim — create Salesforce CRM Task subject "EXCEPTION: [exception_type] — Order [order_id]" assigned to queue "Dispatcher_OnDuty" (confirm queue name in CRM review); Priority=High; DueDate=immediate. Fallback if CRM Task creation fails: ET-05 path. Do not deploy until routing tested end-to-end., escalation_reason} | Escalation routes to dispatcher on duty; human agent communicates with customer during resolution — agent does not draft a customer message for exception cases |
| A9 | Log case to CRM | Inquiry resolved (human agent sends response or confirms escalation) | All activity records; human agent's approval record; outcome | CRM case record: {case_id, inquiry_channel, order_id, customer_id, resolution_type, response_sent_by_human_timestamp, agent_pack_id, human_approver_id, outcome_notes} | Human agent confirms case closure; agent logs on confirmation — does not log "resolved" without human confirmation signal |

---

## 4. KPI Framework

| KPI | Definition | Baseline | Target | Measurement method | Reporting cadence |
|-----|-----------|---------|--------|-------------------|-------------------|
| K1: Response preparation time | Time from inquiry received (A1) to response draft delivered to agent (A5) | Unknown — no current measurement; estimated 2–3 min lookup time [INFERRED] | ≤10 seconds for standard cases (TC-01) | CRM case log: A1 received_timestamp vs. A5 draft_delivered_timestamp | Daily for first 30 days; weekly thereafter |
| K2: Human agent handling time (with agent) | Time from draft received by human agent to response sent to customer | ~4 min/case current-state [SCENARIO] | ≤60 seconds/case for standard TC-01 cases | CRM case log: draft_delivered_timestamp vs. response_sent_timestamp | Weekly |
| K3: Standard-case containment rate | % of ETA inquiries handled as TC-01 (standard) without requiring escalation or exception routing | Unknown — exception rate unconfirmed [ASSUMED] | Establish baseline in first 30 days; target ≥75% standard containment | CRM: count of STANDARD classifications (A4) vs. total inquiries | Monthly |
| K4: False-STANDARD rate | % of cases classified as STANDARD (A4) that the human agent subsequently identifies as an exception | 0% (no agent; humans catch their own errors) | <5% false-STANDARD rate | Human agent correction log: cases where agent set "approved" then corrected | Monthly |
| K5: Escalation accuracy | % of EXCEPTION cases (A4) that the human agent confirms were correctly classified as exceptions | Unknown baseline | ≥90% escalation classification accuracy within 90 days | Human agent confirmation field in CRM escalation record | Monthly |
| K6: GPS data freshness (Wave 2) | % of GPS-narrowed ETA cases where GPS last-ping is <15 minutes old at time of response draft | N/A (Wave 1) | ≥85% of GPS-assisted cases have fresh (<15 min) GPS data | Agent log: GPS timestamp vs. response draft timestamp | Monthly (Wave 2 only) |
| K7: Audit trail completeness | % of resolved ETA cases with complete CRM case record (all A9 fields populated, human approver ID captured) | 0% (no structured trail currently [ASSUMED]) | 100% of resolved cases have complete record | CRM: completeness check on required fields per case | Weekly |

---

## 5. Autonomy Matrix

| Activity ID | Autonomy level | Why | Oversight rule |
|-------------|---------------|-----|----------------|
| A1 — Receive and parse inquiry | Acts + Human Notified | Intake and parsing is deterministic. No customer-facing action taken. Parsing errors are non-consequential — human agent is notified of the incoming inquiry regardless. | Human agent sees all incoming inquiries in queue; can override agent's parsed order number if incorrect |
| A2 — CRM match (customer + order) | Acts + Human Notified | CRM lookup is a deterministic API call. High-confidence matches proceed automatically. Match result is reviewed by human before response is drafted. | If match_confidence < 0.8 (provisional threshold), ET-01 triggers: human agent manually confirms the correct order before A3 proceeds |
| A3 — Retrieve delivery status and window | Acts + Human Notified | Pure data retrieval from CRM. No judgment involved. Data freshness timestamp is always included in output so human can assess staleness. | Human sees data freshness in draft; can query CRM directly if timestamp is >30 minutes old |
| A4 — Classify delivery status | Acts + Human Notified for STANDARD; Proposes + Human Approves for EXCEPTION | STANDARD classification is low-risk — if wrong, human catches it in A5 review. EXCEPTION classification triggers immediate escalation and requires human to confirm exception type before routing. | Human agent confirms exception type (A8) before escalation is dispatched. Agent does not send any customer communication while an exception is pending. Wave 1 PENDING_GPS: treat as STANDARD; A5 draft includes advisory note "Customer previously requested tighter window — human may choose to call dispatch". Agent does not make dispatch contact decision. |
| A5 — Assemble response draft | Proposes + Human Approves | Response draft contains text that will reach the customer. This is the most consequential agent output. Human must explicitly review, personalise if needed, and approve before any send. | "Approved to send: YES/NO" field is mandatory and non-nullable. No send path exists without a YES. Send action is performed by human agent, not agent software. |
| A6 — Retrieve GPS last-ping [Wave 2] | Acts + Human Notified | GPS retrieval is a deterministic API call with no customer-facing output at this step. Staleness flag triggers ET-03 if >15 min old. | Human agent sees staleness flag in A7 draft; can choose not to include GPS estimate if data is too old |
| A7 — Generate narrowed ETA estimate [Wave 2] | Proposes + Human Approves | GPS-derived estimate is explicitly a prediction, not a commitment. Incorrect estimates damage customer trust. Human reviews basis of estimate and approves inclusion in response. | Agent labels estimate clearly as "estimated, not confirmed" with explicit basis statement. Human agent can override estimate or omit it from response. |
| A8 — Route exception to handler | Acts + Human Notified | Exception routing is deterministic once A4 classifies EXCEPTION. The routing action is internal (dispatcher notification), not customer-facing. | Human agent is immediately notified of exception routing; dispatcher receives escalation package; neither sends customer response until exception is resolved |
| A9 — Log case to CRM | Acts + Human Notified | Case logging is a deterministic write operation triggered after human agent confirms resolution. No judgment involved. | Human agent's confirmation signal is the trigger. Agent does not log "resolved" without it. CRM completeness check runs daily; alerts team lead on any incomplete records. |

---

## 6. Escalation Triggers

| Trigger ID | Trigger | Detection signal | Escalate to | Response SLA | Temporary fallback |
|------------|---------|-----------------|-------------|-------------|-------------------|
| ET-01 | A2 CRM match confidence <0.8 — order or customer cannot be reliably matched | match_confidence field below threshold after CRM API response | Human agent (assigned) | Human agent manually looks up order within 60 seconds; agent waits | Agent holds inquiry in pending state; no draft generated until match confirmed |
| ET-02 | A4 classification = EXCEPTION (delivery failed, route diverted, not yet dispatched) | exception_flags from CRM status OR delivery_status not in {IN_TRANSIT, SCHEDULED, OUT_FOR_DELIVERY} | Dispatcher on duty (exception handler) + human agent | Dispatcher notified immediately; human agent takes over customer communication | Agent prepares exception summary pack (order status, route, last known event) but does not draft a customer message; human agent communicates using agent data pack |
| ET-03 | GPS data stale >15 minutes (Wave 2) | GPS last_gps_timestamp > 15 min before response draft timestamp | Human agent (assigned) | Human agent decides whether to include GPS estimate with explicit staleness caveat or fall back to 4-hour window | Agent includes staleness warning in draft: "GPS data is [N] min old — confirm before narrowing window" |
| ET-04 | Customer message contains damage, claim, or complaint signal | Keyword pattern in inquiry_text: "damage", "damaged", "broken", "claim", "compensation", "complaint", "dispute" | Duty dispatcher + Customer Ops team lead | Immediate routing to HUMAN_ONLY handler; no ETA response sent | Agent generates alert: "Inquiry contains damage/claim language — do not send ETA response until reviewed by team lead" |
| ET-05 | CRM API unavailable or returning errors | A2 or A3 API call returns error or timeout | IT support + Customer Ops team lead | IT 4-hour response SLA; manual fallback within 15 minutes | Agent notifies human agents that CRM lookup is unavailable; all ETA inquiries handled manually; agent logs each manual case for catch-up when API restores |
| ET-06 | Customer inquiry is third or more contact on the same order | CRM lookup reveals 2+ prior ETA inquiries on same order_id within 48 hours | Customer Ops team lead | Team lead reviews case for pattern (failed delivery? customer not in? incorrect address?) before response is sent | Agent flags in draft: "Customer has contacted [N] times about this order — review before responding" |
| ET-07 | Human agent override: agent draft rejected by human | Human agent sets "Approved to send: NO" and corrects draft content | Customer Ops team lead (for pattern tracking) | Team lead reviews overrides weekly; if >5% override rate, flag logic reviewed | Human agent sends corrected response; agent logs the override event and original draft for review |
| ET-08 | Driver app GPS API unavailable (Wave 2) | A6 returns error or timeout | IT support | Fall back to 4-hour window response (A5 standard path); no delay to customer | Agent automatically falls back to standard response draft without GPS component; human agent informed that GPS data is unavailable |

---

## 7. Failure Modes

| Failure mode ID | Failure mode | Consequence | Detection | Mitigation |
|----------------|-------------|-------------|-----------|-----------|
| F1 | CRM delivery status stale at time of inquiry — delivery has failed or been diverted but CRM not yet updated | Agent drafts a response confirming an ETA for a delivery that has already failed; customer is misled | Data freshness timestamp in A3 output; human agent reviews timestamp before approving; ET-02 fires if exception flag is present in CRM | Include data freshness timestamp in every response draft with a human-visible staleness indicator. If last_crm_update > 30 min ago, add "Note: data last updated [N] minutes ago — verify with dispatch if critical" to draft |
| F2 | Order number parsing failure — customer provides partial order number, nickname, or reference number | Agent cannot match to CRM; inquiry stalls in ET-01 pending state; customer waits | match_confidence < 0.8; ET-01 triggers; human is notified | Human agent manually matches within 60s SLA; agent does not guess at partial matches. Do not proceed to A3 without confirmed match. |
| F3 | Response template contains incorrect or outdated language | Customer receives a draft that is grammatically correct but factually wrong (wrong depot name, wrong contact number) | Human agent review step (A5) is the primary catch; template version is logged in agent pack | Maintain response template library with version numbers; agent logs template version used in every response pack; template review cycle every 30 days |
| F4 | Exception classification miss — damaged consignment case is classified as STANDARD | Agent drafts an ETA response for a delivery that should be escalated for damage handling; dispatcher is not notified | Customer may receive an ETA; damage case is not actioned; ET-04 keyword check is the safety net | ET-04 keyword scan of inquiry_text is the primary safety net for damage language. Additionally: if CRM delivery_status = "EXCEPTION" for any reason, always escalate regardless of parsed text. False-STANDARD rate (K4) is monitored monthly — if >5%, classification logic is reviewed. |
| F5 | GPS estimate is wrong — last-ping was at a location already passed (Wave 2) | Customer receives a narrowed ETA that is incorrect; trust damaged | GPS timestamp staleness (ET-03 fires if >15 min); human agent reviews basis of estimate in A7 | GPS estimate draft includes explicit basis statement ("GPS last-ping at [location] at [time]"). Human agent must verify plausibility before approving. If GPS data appears implausible (location behind current expected position), human overrides with 4-hour window. |
| F6 | CRM case log incomplete — human agent resolves inquiry without confirming A9 | No audit record of resolution; cannot reconstruct what was communicated to customer if dispute arises | Daily CRM completeness check: compare open inquiry cases vs. A9 records; alert team lead on gaps | Team lead receives daily alert on incomplete case records. Human agent workflow reminder: case cannot be marked "closed" without A9 completion. If agent cannot write A9 (CRM API failure), manual log entry required by end of shift. |
| F7 | Agent deployed without GPS integration confirmed (Wave 2 feature incorrectly enabled) | Agent attempts A6 GPS lookup; API does not exist or is not authorised; errors cascade; ETA responses delayed | A6 API call fails; ET-08 fires | GPS integration (A6/A7) is feature-flagged. Default state is OFF. Activation requires: (a) driver app API confirmed by IT (discovery Q1 answered), (b) integration tested against sandbox, (c) team lead approval. Do not enable in production until all three conditions are met. |

---

## 8. Buildability Split

### Can be built now (Wave 1 — pre-discovery-resolution)

The following activities are buildable without any outstanding discovery answers, assuming Salesforce CRM REST API access is confirmed (this is stated in the scenario brief [SCENARIO] and is the primary prerequisite):

- **A1 (Inquiry intake and parsing):** Channel-agnostic intake; order number extraction from message text; customer ID lookup. Standard NLP pattern extraction. Buildable as standalone intake service.
- **A2 (CRM match):** Salesforce REST API query by order number and customer ID. API is confirmed available [SCENARIO]. Schema confirmation is required before build but is a low-risk step (Salesforce has well-documented APIs).
- **A3 (Delivery status and window retrieval):** CRM data pull; delivery status, scheduled window. Same API dependency as A2.
- **A4 (Status classification):** Deterministic decision tree: is delivery_status in the STANDARD set? If not, classify EXCEPTION. Buildable as rule-based classifier; no ML required in Wave 1.
- **A5 (Standard response draft):** Template library + field population. Response templates are pre-authored by Customer Ops team; agent selects and populates. Buildable now; requires template library sign-off from Customer Ops lead.
- **A8 (Exception routing):** Deterministic routing based on A4 classification. Requires dispatcher on-duty notification mechanism (CRM task creation or Slack/Teams message — confirm preferred channel).
- **A9 (Case logging to CRM):** CRM write via REST API. Write capability confirmed as available in Salesforce standard edition [ASSUMED]. Confirm write scope in CRM API access review.

### Blocked pending clarification (discovery-dependent)

| Activity | Blocker | Required discovery answer | Default assumption if not answered |
|----------|---------|--------------------------|-------------------------------------|
| A6 — GPS last-ping retrieval | Driver app API not confirmed to expose GPS data via internal REST endpoint [INFERRED] | Q1 (discovery questions): Does driver app expose real-time GPS via internal REST API? | Default: GPS integration blocked; A6 not built; Wave 1 delivers 4-hour window only |
| A7 — Narrowed ETA estimate | Depends on A6 confirmation | Same as A6 | Default: no narrowed estimate in Wave 1 |
| A4 keyword scan (ET-04) | Requires approved keyword list for damage/complaint detection | Customer Ops team lead to approve keyword pattern list | Provisional list: ["damage", "damaged", "broken", "claim", "compensation", "complaint", "dispute", "refuse", "refused"] |

### Blocked pending integration (systems-dependent)

| Activity | Blocker | Required integration action |
|----------|---------|----------------------------|
| A6/A7 — Driver app GPS | Driver app internal API endpoint, auth mechanism, and GPS field schema unconfirmed | IT team to confirm endpoint; test against sandbox; confirm response format and field names |
| A5 template delivery — phone channel | Phone-assist agent workflow for populating and approving response is manual | Define handoff protocol: how does agent deliver draft to phone-handling agent? (CRM screen pop? Internal message?) |

### Required discovery follow-ups (before Wave 2 commit)

1. **Q1 (driver app API):** Confirm existence of internal REST API, GPS field availability, auth mechanism, and latency profile. This is the single most important blocker for TC-02 (GPS-narrowed ETA) and determines whether the Wave 2 GPS feature is a 2-week integration or a 6-month development project.
2. **CRM write API scope:** Confirm that the Salesforce CRM REST API allows case creation and field writes from an external agent. (Salesforce APIs generally permit this but licence tier and admin config can restrict it.)
3. **Response template library:** Customer Ops lead to review and approve the template set used in A5 before production deployment. Templates should cover: standard in-transit, standard scheduled (not yet dispatched), exception routing acknowledgement.
4. **Notification channel for A8 exception routing:** Confirm preferred channel for notifying dispatcher on-duty of escalated exception cases (CRM task? Slack? Internal message system?).
5. **K3 baseline measurement:** Before deploying agent, measure the current standard-vs-exception ratio in ETA inquiries over a 30-day period. This is the baseline for K3 (containment rate) and shapes Wave 1 capacity planning.

# 05 — System / Data Inventory
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Source material: scenario-input.md (artefacts 1–5), 04-agent-purpose-document.md
> Author: ATX Stage 5 synthesis

---

## 1. Dependency Inventory

### System dependencies

| Dep ID | System / data asset | Needed for activity | Availability state | Access path | Data owner | Notes |
|--------|--------------------|--------------------|-------------------|-------------|-----------|-------|
| D1 | Salesforce CRM — read (order status, delivery window, route, driver) | A2, A3, A4, A5, A9 | **Available now** | REST API confirmed [SCENARIO] | Customer Ops / IT | API schema confirmation required before build; standard Salesforce REST API expected |
| D2 | Salesforce CRM — write (case creation, A9 logging) | A9 | **Available now, confirm scope** | REST API write capability (standard Salesforce); depends on licence tier and admin config [ASSUMED] | IT admin | Confirm write permissions for agent service account |
| D3 | Driver App — GPS last-ping, route progress | A6, A7 (Wave 2) | **Blocked — not confirmed** | Assumed internal REST API; in-house iOS/Android app [SCENARIO]; API existence not confirmed | Engineering / IT | **Critical blocker for TC-02 (GPS-narrowed ETA). This is the highest-priority integration gap for Wave 2.** |
| D4 | Driver App — delivery status scan events | A3 (supplementary), A4 | **Blocked — not confirmed** | Same as D3 | Engineering / IT | Would improve A4 classification accuracy for exception detection; Wave 2 consideration |
| D5 | Dispatch Console (Java desktop, Citrix) | TC-08, TC-09 (S3 only — not in scope for ETA agent) | **Not accessible** | No confirmed API surface; Java desktop via Citrix [SCENARIO] | Operations / IT | Not required for ETA agent (S1). Required for S3 dispatch adjustments — API confirmation is discovery Q2. Do not attempt to access from agent software. |
| D6 | Aurum Billing — batch CSV exports | TC-14 (S4 pattern analysis) | **Available with integration work** | Daily CSV files at /exports/aurum/ from 02:00–04:00 GMT [SCENARIO]. File parsing required; no live API. | Finance / IT | Not required for ETA agent. Required for S4 pattern analysis. See §3 for full constraint analysis. |
| D7 | Response template library | A5 | **Available, needs creation** | Internal document; Customer Ops team to author and approve | Customer Ops lead | Templates do not currently exist in structured form [ASSUMED]; must be created and approved before A5 build |
| D8 | CRM delivery status field taxonomy | A4 (classification) | **Available, confirm schema** | Within Salesforce CRM via D1 REST API | IT admin | Field names and valid values for delivery_status must be confirmed from CRM schema before A4 classifier is built |
| D9 | Dispatcher notification channel | A8 (exception routing) | **Available, confirm preferred channel** | CRM task, Slack, internal messaging — channel unconfirmed [ASSUMED] | Customer Ops team lead | Must confirm with dispatcher team: how they want to receive exception alerts |

---

## 2. Access State Summary

| Access state | Dependencies |
|-------------|-------------|
| Available now | D1 (CRM read), D2 (CRM write — confirm scope) |
| Available with integration work | D6 (Aurum batch — file parsing integration), D7 (template library — creation work), D8 (CRM taxonomy — schema review), D9 (notification channel — config) |
| Blocked — not confirmed | D3 (driver app GPS), D4 (driver app delivery events) |
| Not accessible (out of ETA agent scope) | D5 (dispatch console) |

---

## 3. Risk Register

| Risk ID | Dep ID | Risk type | Severity | Description | Mitigation |
|---------|--------|-----------|---------|-------------|-----------|
| R1 | D1 | Reliability | Medium | CRM API returns stale data if delivery status update from dispatch console is delayed | Include data freshness timestamp in every A3 response; human agent checks timestamp before approving response. ET-05 fires if API is unavailable. |
| R2 | D3 | Availability | **High** | Driver app GPS API does not exist or is not accessible to agent services — the entire TC-02 GPS-narrowed ETA feature is blocked | Gate Wave 2 build on explicit API confirmation (discovery Q1). Wave 1 delivers 4-hour window only. Do not build A6/A7 until API is confirmed. Default assumption: blocked. |
| R3 | D3 | Latency | Medium | Driver app GPS last-ping may be >15 minutes stale due to connectivity gaps during route | Flag GPS staleness in response draft (ET-03 fires if >15 min). Human agent decides whether to include GPS estimate. Estimate always includes explicit basis statement with timestamp. |
| R4 | D5 | Compliance | **High** | Any attempt to screen-scrape the dispatch console (Citrix/Java) creates a fragile, unsupported integration — exact pattern as the failed RPA project | Dispatch console is explicitly out of scope for ETA agent. S3 (dispatch adjustments) is HUMAN_ONLY until vendor API is confirmed. No screen-scraping under any circumstances. |
| R5 | D6 | Schema | **High** | Aurum schema changes ~quarterly without notice [SCENARIO]. CSV parsers for batch exports will break on schema change with no advance warning. | Parse files defensively with schema validation; emit schema-mismatch error and alert IT on any unexpected field change. Maintain schema version log. Do not silently parse corrupt/changed files. (Not applicable to ETA agent — ETA agent does not use Aurum.) |
| R6 | D6 | Latency | **High** | Aurum RECON file is T-2 (48h lag). Invoice data is T-1 (24h lag). Any agent claim about billing state is at minimum 24h stale. | All Aurum-derived outputs must include explicit data timestamp and lag warning: "Invoice data as of [date]; reconciliation as of [date]." No agent output represents current billing state. |
| R7 | D2 | Security | Medium | CRM write API for case logging — service account must be scoped to write only case records, not customer financial data or contract terms | CRM service account permissions scoped to minimum required fields; IT admin reviews and approves access scope before production deployment |
| R8 | D7 | Quality | Medium | Response templates authored without Customer Ops team review may contain incorrect information (wrong depot name, wrong contact number, outdated procedures) | Customer Ops team lead reviews and approves all templates before they are activated in A5. Template version tracked in agent pack; review cycle every 30 days. |
| R9 | D1/D8 | Integration | Medium | CRM delivery_status field taxonomy (D8) may not have a clean STANDARD/EXCEPTION mapping — Salesforce custom fields may use inconsistent values across account types | Map all observed delivery_status values from CRM schema review; create explicit allow-list for STANDARD classification in A4; any value not on allow-list defaults to EXCEPTION (safe failure mode) |

---

## 4. Legacy Billing Batch Export Analysis (Aurum Billing)

This section documents the Aurum Billing constraints in full. These constraints are not relevant to the primary ETA agent (S1) but are critical design constraints for any S4 (billing dispute) work, and must be understood by any team working on TC-10 through TC-14.

### 4.1 Export file catalogue [SCENARIO — Artefact 5]

| File | Cadence | Lag | Primary use |
|------|---------|-----|------------|
| APEX_BILL_DAILY_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Invoice header data; AMT_NET, AMT_FUEL_SURCH, AMT_VAT, AMT_GROSS |
| APEX_FUEL_SURCH_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Fuel surcharge line items; FUEL_RATE_TIER, FUEL_PCT, FUEL_AMT; CALC_USER=SYS_BATCH |
| APEX_CREDITS_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Manual credits; APPROVER_ID, AUDIT_REF |
| APEX_RECON_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-2 (24h lag beyond invoice) | Reconciliation against received payments; DISPUTE_OPEN, RESOLVED_CR_APPLIED flags |
| APEX_DISPUTES_OPEN_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Open dispute snapshot; point-in-time, not transactional history |
| APEX_AGED_RECEIVABLES_YYYYMMDD.csv | Weekly (Friday) | T-1 (as of Friday) | Customer ageing buckets; up to 7 days stale mid-week |
| APEX_CUSTOMER_MASTER_YYYYMMDD.csv | Monthly (1st) | T-0 to T-30 | Customer master; ACCT_MGR, CR_LIMIT, CONTRACT_TYPE; up to 31 days stale |

### 4.2 What the agent CAN do with Aurum data

- **Read and parse all 7 export files** to extract historical invoice state, dispute patterns, credit records, and ageing status [SCENARIO]
- **Identify repeat-dispute customers** by joining APEX_DISPUTES_OPEN with APEX_BILL_DAILY via INVOICE_NO (cross-file join is required — no DISPUTE_AMT field in disputes file) [SCENARIO]
- **Detect AUDIT_REF gaps in credits:** join APEX_CREDITS with expected audit records; flag any credit where AUDIT_REF is null or missing from the expected audit log [SCENARIO — the £170 Sandra credit has no AUDIT_REF]
- **Flag fuel surcharge tier anomalies:** APEX_FUEL_SURCH shows FUEL_PCT varies within the same tier (9.37%–12.00% both in T3 on Artefact 5 data); agent can flag invoices where FUEL_PCT appears outside expected tier range for review [SCENARIO]
- **Generate daily dispute summary** for COO/account managers: open dispute count, ageing, repeat customers, escalation recommendations
- **Compute data freshness context:** agent knows RECON is T-2; it must always label any reconciliation-derived state with the date of the underlying file, not the current date

### 4.3 What the agent CANNOT do with Aurum data

- **Modify any invoice, surcharge, or credit in Aurum** — there is no write API. Period. [SCENARIO]
- **Adjust a fuel surcharge on an individual invoice** — fuel surcharges are auto-calculated by SYS_BATCH at invoice generation time; they cannot be adjusted post-generation except via a manual ticket to Aurum support (48h turnaround) [SCENARIO — Artefact 2]
- **Apply or reverse a goodwill credit** — credits require a manual Aurum support ticket or the manual override that Sandra used (which bypasses the AUDIT_REF requirement). Neither is an agent action [SCENARIO]
- **Access real-time billing state** — the most recent invoice data is T-1 (last night's batch). The most recent reconciliation state is T-2 (two nights ago). There is no real-time billing API. [SCENARIO]
- **Query invoice state within 24 hours of invoice generation** — a dispute raised on the same day as the invoice will not appear in Aurum batch data until the following morning's export
- **Detect schema changes proactively** — Aurum schema changes ~quarterly without notice [SCENARIO]; the agent must detect changes defensively at parse time, not in advance

### 4.4 Structural implication for S4 automation ceiling

The combination of read-only batch access, 24–48h data lag, and 48h modification turnaround means:

- Billing dispute resolution (TC-11, TC-12, TC-13) cannot be automated above HUMAN_LED_WITH_AGENT_SUPPORT — the agent can prepare the case, but a human must take every action that changes billing state.
- Goodwill credit application (TC-13) is HUMAN_ONLY with no path to automation without Aurum replacement or a write API.
- The existing unaudited credit workaround (Sandra's £170, no AUDIT_REF) represents a governance risk that the agent can detect (by scanning APEX_CREDITS for missing AUDIT_REF) but cannot fix by itself.
- Any claim about "resolving billing disputes with AI" in this environment means "AI helps prepare the case and detect patterns" — not "AI resolves disputes." The CEO's reference to a competitor saving £1.2M annualised likely assumes a modern billing system with real-time API access, not a 2008 Oracle batch system.

---

## 5. Gap-to-Action Plan

| Gap ID | Gap description | Impacted activities | Proposed action | Owner | Priority |
|--------|----------------|--------------------|-----------------|----|---------|
| G1 | Driver app GPS API existence and spec unconfirmed | A6, A7 (Wave 2) | Discovery Q1: ask Sarah Whitmore if driver app exposes real-time GPS via internal REST API; if yes, engage Engineering for endpoint spec and auth mechanism | Engineering lead | **Critical (Wave 2 blocker)** |
| G2 | CRM delivery_status field taxonomy and valid values unconfirmed | A4 classifier | IT admin to run CRM schema export; identify all values for delivery_status field and map to STANDARD / EXCEPTION classification | IT admin | High (Wave 1 prerequisite) |
| G3 | CRM write API scope for case logging (A9) | A9 | IT admin to confirm write permissions for agent service account; scope to minimum required fields | IT admin | High (Wave 1 prerequisite) |
| G4 | Response template library does not exist | A5 | Customer Ops team lead to author and approve set of response templates (in-transit, scheduled, exception routing acknowledgement); review cycle every 30 days | Customer Ops lead | High (Wave 1 prerequisite) |
| G5 | Exception routing notification channel for A8 unconfirmed | A8 | Customer Ops team lead + dispatcher to confirm preferred notification channel (CRM task vs. messaging system) | Dispatcher team lead | Medium (Wave 1 prerequisite) |
| G6 | Dispatch console API surface completely unconfirmed — S3 HUMAN_ONLY pending | TC-08, TC-09 | Discovery Q2: ask Sarah Whitmore about dispatch console vendor; contact vendor to confirm API availability or lack thereof | IT lead | High (S3 scope gate) |
| G7 | Credit authority levels not formally documented — TC-13 HUMAN_ONLY pending policy definition | TC-13 | Discovery Q3: ask Sarah Whitmore who can apply credits and at what threshold; formalise in policy before any S4 resolution automation is designed | COO + Finance | High (S4 governance gate) |
| G8 | §4.3 (damaged consignments) blank in SOP — TC-06 HUMAN_ONLY pending policy definition | TC-06 | Discovery Q4: ask Sarah Whitmore why §4.3 was never completed; identify decision authority; complete policy before any S2 damage-exception automation | COO + Ops | High (S2 governance gate) |
| G9 | Sandra's dual ACCT_MGR + dispute handler role not reviewed by COO | TC-11, TC-13 | Discovery Q6: ask Sarah Whitmore if this role structure is known and intentional; if not, flag as governance gap requiring remediation | COO | Medium (governance risk) |
| G10 | Aurum schema change detection — no advance notice mechanism | TC-14 | Implement defensive schema validation on all 7 Aurum CSV parsers; log schema mismatch as incident; alert IT and Finance on any schema change detected | Engineering / IT | High (operational reliability) |

---

## 6. Assumptions and Confidence

| Assumption | Tag | Confidence | Validation action |
|-----------|-----|-----------|-------------------|
| Salesforce CRM REST API allows read access to order, route, driver, and delivery window fields | [SCENARIO] | High — REST APIs stated as available | CRM API schema review; confirm field names and access scope |
| Salesforce CRM REST API allows write access for case logging | [ASSUMED] | Medium — standard Salesforce capability but depends on licence tier and admin config | IT admin to confirm write scope for agent service account |
| Driver app is in-house iOS/Android with an internal REST API that can be queried by server-side agent | [INFERRED] | Medium — in-house app suggests internal API exists; but architecture is not confirmed | Discovery Q1 — highest priority unknown |
| Dispatch console (Java/Citrix) has no REST API accessible by external agent software | [INFERRED] | Medium — "limited API surface" stated; actual vendor API status unconfirmed | Discovery Q2 |
| Aurum exports land at /exports/aurum/ daily between 02:00–04:00 GMT reliably | [SCENARIO] | High — stated in scenario brief | Confirm with IT the actual reliability record of the export job; any frequent failures would affect TC-14 utility |
| Aurum APEX_CREDITS AUDIT_REF field is intended to be mandatory but is not enforced | [SCENARIO] | High — Sandra's £170 credit has no AUDIT_REF; the field exists in schema but the credit was applied without it | No validation needed — direct evidence; recommend audit of all credits with null AUDIT_REF |
| The 2024 chatbot failure was due to poor customer experience design, not fundamental technical limitations | [INFERRED] | Medium — stated that customers hated it; reason is not specified | Discovery Q5 — understanding the failure mode is critical to not repeating it |
| The RPA billing reconciliation failure was caused by Aurum schema changes breaking the parser | [INFERRED] | High — scenario states "broke whenever Aurum's schema changed"; consistent with quarterly schema changes | Discovery Q5 — confirm root cause; design Aurum integration to be schema-change resilient |


# 06 — Discovery Questions for Sarah Whitmore (COO)
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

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


# CLAUDE.md — G2: Apex Distribution Customer Operations

> Scenario: Gate 2 — Apex Distribution Customer Operations Agentic Transformation
> ATX Specification v1.0 — 2026-05-06
> Source of truth: specification-synthesis-loop/2026-05-06/

This file governs all implementation work for the Apex ETA Lookup Agent (primary target) and any future Customer Operations agent work in this scenario. Read this before writing any code, designing any integration, or making any design decision.

---

## Scenario Identity

- **Organisation:** Apex Distribution Ltd, Birmingham, UK
- **Function:** 35-person Customer Operations team
- **COO:** Sarah Whitmore (primary stakeholder, sceptical of chatbots, two prior failed automations)
- **Primary build target:** S1 — ETA Inquiries → Apex ETA Lookup Agent
- **Build approach:** Supervised first (AGENT_LED_WITH_OVERSIGHT for Wave 1); trust-building phase before expanding autonomy

---

## Read First — Artifact Reading Order

Read the following artifacts in order before any implementation decision. Each is a dependency for the next.

1. [`01-cognitive-load-map.md`](01-cognitive-load-map.md) — Four work streams decomposed; micro-tasks; breakpoint inventory; critical lived-vs-documented gaps (SOP stale, §4.3 blank, GPS not in CRM, Sandra's unaudited credits). Establishes which tasks are judgment-intensive vs. routine.
2. [`02-delegation-suitability-matrix.md`](02-delegation-suitability-matrix.md) — 14 task clusters scored across 5 dimensions; delegation archetypes assigned with rationale; anti-pattern check; escalation triggers ET-01 through ET-10. These archetypes are the authoritative delegation decisions — do not override without COO sign-off.
3. [`03-volume-value-analysis.md`](03-volume-value-analysis.md) — Four-stream priority scoring (Volume × 0.4 + Value × 0.4 + Feasibility × 0.2); S1 ETA inquiries confirmed as primary target (score 4.0); runner-up S2; S3 and S4 excluded from near-term build for documented reasons.
4. [`04-agent-purpose-document.md`](04-agent-purpose-document.md) — Authoritative scope, activity catalog (A1–A9), KPI framework (K1–K7), autonomy matrix, escalation triggers (ET-01 through ET-08), failure modes (F1–F7), and buildability split. This is the design contract for the Apex ETA Lookup Agent.
5. [`05-system-data-inventory.md`](05-system-data-inventory.md) — All required systems and data dependencies mapped; access state per dependency; risk register; full Aurum Billing constraint analysis; gap-to-action plan (G1–G10). Defines what is available, what is blocked, and what must be confirmed before build.
6. [`06-discovery-questions.md`](06-discovery-questions.md) — Seven prioritised questions for Sarah Whitmore, each with design impact, expected answer range, and default assumption. Q1 (driver app GPS API) is the highest-priority unresolved design gate for Wave 2. Resolving Q1–Q5 unblocks the majority of blocked activities in artifact 04.

---

## Non-Negotiable Constraints

These constraints are not design suggestions. They are hard guardrails derived directly from scenario artefacts and the minimum safe autonomy posture. Violating any of these changes the agent from "decision support tool" to "operational liability."

### 1. No autonomous dispatch decisions — ever

The Apex ETA Lookup Agent must never make a routing decision, modify a dispatch assignment, or issue an instruction to a driver. The dispatch console is explicitly out of scope. This is permanently non-negotiable, not temporarily deferred. Any code path that writes to, reads from, or interacts with the dispatch console (Java desktop, Citrix) is a defect. The HUMAN_ONLY archetypes for TC-08 and TC-09 (dispatch adjustments) are not revisable until a dispatch console vendor API is confirmed AND a safety/compliance review is completed. Neither condition is currently met.

### 2. No direct customer communication without human review

No text generated by this agent reaches a customer under any circumstances without a named human Customer Ops agent reviewing and explicitly approving the send action. The "Approved to send: YES/NO" field in every response draft (activity A5) is mandatory and non-nullable. There is no "send without review" fast-path — not even for operationally routine cases. This constraint addresses the root failure pattern of the 2024 chatbot, where customers received automated responses they hated. The agent's output is always an internal draft, not a customer message.

### 3. No Aurum write assumptions

Aurum Billing has no real-time API, no webhook, and no write capability accessible to any agent. Invoice modifications require a manual support ticket with 48h turnaround. Schema changes happen quarterly without notice. Any design that assumes the agent can: modify an invoice, adjust a fuel surcharge, apply a credit, or access real-time billing state is wrong. These assumptions are structural, not a gap to be closed with integration work in short-term build. Any code path that treats Aurum as a writable or real-time system must be removed. TC-13 (goodwill credit application) is HUMAN_ONLY — no exceptions.

### 4. No GPS integration in Wave 1

The driver app GPS API existence is not confirmed. Activity A6 (GPS last-ping retrieval) and A7 (narrowed ETA estimate) are feature-flagged OFF by default. They must not be enabled in any environment until: (a) driver app API is confirmed by Engineering/IT in response to discovery Q1, (b) integration is tested against a sandbox, and (c) Customer Ops team lead approves Wave 2 launch. Deploying A6/A7 before these conditions are met is a failure mode (F7 in artifact 04).

### 5. No hallucinated integrations

Artifact 05 is the authoritative inventory of what systems are available, what is confirmed, and what is blocked. If you need a data source that is not listed in artifact 05 as "available now," do not assume it is accessible. Log the gap against the relevant Gap ID (G1–G10) and escalate. Do not silently fall back to a fabricated data source, a hardcoded assumption, or a plausible-sounding integration that was not in the scenario. The dispatch console and Aurum Billing are the two most likely surfaces for hallucinated integrations — both are explicitly restricted.

### 6. SOP v2.3 is not a usable ruleset

SOP v2.3 references a decommissioned system (DispatchHub, retired October 2024). Any implementation that follows the SOP for exception handling will execute steps against a system that no longer exists. Do not use SOP v2.3 as an executable ruleset for any S2 (delivery exceptions) automation. §4.3 (damaged consignments) is blank. TC-06 (damaged consignment resolution) is HUMAN_ONLY with no rule to apply — the correct agent action is always immediate escalation to the duty dispatcher.

---

## Working Style

Follow these steps in order for every implementation task in this project:

1. **Identify which artifact 04 activities are in scope.** Name the Activity IDs (A1–A9) explicitly. If the task does not map to a named activity, either map it correctly or flag that it is out of scope before proceeding.

2. **Check the buildability split (artifact 04 §8).** If the activity is classified as "blocked pending clarification" or "blocked pending integration," do not begin implementation. Document which Gap ID from artifact 05 is blocking it and which discovery question from artifact 06 is required to unblock it.

3. **Check the autonomy matrix (artifact 04 §5).** Confirm the autonomy level for the activity. If the level is "Proposes + Human Approves," implement the human gate as a hard constraint, not a soft advisory check. The gate cannot be bypassed.

4. **Implement the confirmed scope in small, testable increments.** Each increment should produce a verifiable output (a populated response draft, a CRM case record, a structured escalation package) that can be inspected without running the full pipeline.

5. **Test integration points against live systems before full build.** For CRM (D1): confirm field names and delivery_status taxonomy from API schema before building A4 classifier. For driver app GPS (D3, Wave 2 only): test GPS endpoint against sandbox before enabling A6 in any environment.

6. **After each increment, summarise:** what was built, what the test result was, what remains, and whether any new blockers surfaced. If a new blocker surfaces, add it to artifact 05 gap-to-action plan (Gap IDs continue from G10).

---

## Escalate to Human When

Stop implementation and escalate to Sarah Whitmore (COO) or Customer Ops team lead in any of these situations:

- A design or implementation decision would cross the six non-negotiable constraints above — especially: any path where the agent could send a customer response without human approval, or interact with the dispatch console, or assume Aurum write capability.
- A required system (artifact 05) is newly discovered to be unavailable, restricted, or architecturally different from the documented state.
- A discovery question from artifact 06 would change the archetype of a task cluster in artifact 02 if answered differently from the default assumption.
- The CRM API schema, on confirmation, differs materially from the assumed structure in a way that affects A4 classification logic (e.g., delivery_status values do not map cleanly to STANDARD/EXCEPTION).
- GPS data (D3, Wave 2) behaves inconsistently — latency >30 seconds, stale data rate >30%, or GPS values that appear geographically implausible.
- An escalation trigger (ET-01 through ET-08) fires at a rate that suggests a systematic classification problem rather than individual edge cases.
- K4 (false-STANDARD rate) exceeds 5% in any 30-day period — this means the agent is classifying exception cases as standard and sending incorrect ETA estimates.
- An audit trail write (A9) fails for any reason and cannot be completed within the same business day.
- Sarah Whitmore's Q6 answer (Sandra's dual role) indicates that unaudited credit application is a known practice that was not reviewed — this requires an immediate governance conversation, not just a design adjustment.

---

## Buildability Boundary Reminder

See artifact 04 §8 for the full buildability split. Summary:

**Buildable now (Wave 1 — no discovery blockers, CRM API access confirmed):**

| Activity | Description |
|----------|-------------|
| A1 | Inquiry intake and parsing — channel-agnostic |
| A2 | CRM match by order number / customer ID |
| A3 | Delivery status and window retrieval from CRM |
| A4 | Status classification (STANDARD / EXCEPTION) — rule-based |
| A5 | Standard response draft assembly with mandatory human approval gate |
| A8 | Exception routing to dispatcher on duty |
| A9 | CRM case logging on human confirmation |

**Blocked — do not build until resolved:**

| Activity | Blocking gap | Required confirmation |
|----------|-------------|----------------------|
| A6 — GPS last-ping | G1 — Driver app API unconfirmed | Q1: driver app REST API confirmed by Engineering/IT |
| A7 — Narrowed ETA estimate | G1 — same as A6 | Q1 |
| A4 EXCEPTION keyword scan (ET-04) | Approved keyword list | Customer Ops team lead approval |

**The GPS integration (A6/A7) is the highest-value blocked feature.** Discovery Q1 is the critical path. Every day spent confirming the driver app API spec is a day that directly unblocks the Wave 2 feature that customers most want.
