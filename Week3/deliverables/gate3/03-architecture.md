# 03 — Agentic Solution Architecture
# MedFlex Engagement — Gate 3

> Status: Gate 3 submission — 2026-05-13
> Source material: Gate3-Participant-Pack.md, discovery-results.md, 01-problem-framing.md, 02-intake-scope.md
> Author: Denis Yakovlev

---

## 1. Architecture Overview

The MedFlex agentic system transforms shift matching from a serial, human-initiated workflow into a parallel, agent-driven pipeline where the human coordinator's role shifts from decision-maker to exception handler.

**Design principle:** Agents are the mechanism of throughput, not a feature label on a deterministic system. The matching decision requires contextual reasoning that a rule engine cannot reach — weighing credential validity against availability against quality score against hospital preference against nurse preference, in the presence of concurrent multi-hospital submissions, while surfacing only the cases where that reasoning is genuinely uncertain.

**Two-phase autonomy ramp:**

| Phase | Transition criteria | Autonomy posture | Human role |
|---|---|---|---|
| Phase 0 — Coordinator review mode | Starts Week 1; transitions when metric criteria are met (see below) | Agent produces ranked proposals; coordinator confirms every submission | Coordinator validates all agent outputs; calibrates confidence thresholds from real decisions |
| Phase 1 — Confidence-routed autonomy | Unlocked by demonstrated performance metrics on pilot slice, plus Marcus sign-off (see ADR-01) | High-confidence proposals (>= threshold) auto-submit within pilot boundary; below-threshold cases escalate to coordinator | Coordinator handles escalated cases; monitors no-show flags and override queue |

The threshold for Phase 1 autonomous submission is **not set in this document**. It must be calibrated with coordinators in Phase 0 using real decision data, then presented to Marcus for sign-off with a consequences framework. (See ADR-01.)

**Phase 0 to Phase 1 transition is metric-gated, not time-gated.** The transition requires all four of the following to be confirmed simultaneously:

1. Coordinator override rate < 5% on reviewed cases over a minimum of 100 reviewed decisions
2. Hospital callback rate on any auto-verified proposals (staging-mode) < 3%
3. Parse escalation rate (parse_confidence < 0.7 cases as a share of total intake) < 15%
4. Marcus formal sign-off on the calibrated threshold (per ADR-01)

If these criteria are not met by Week 6, Phase 0 continues. The week range in the delivery milestones (D1, Section 3.4) describes the expected window, not a fixed commitment.

---

### 1.1 Phase 0 Capacity and Pilot Ramp

The coordinator review layer in Phase 0 does not route all 960 daily decisions through the agent pipeline on day one. A controlled pilot slice is introduced first. This directly addresses the capacity concern raised during review: eight coordinators cannot absorb a full-network agent review queue while maintaining their existing manual workflow.

**Pilot slice definition:** The initial pilot routes 50–100 shift requests per day through the agent pipeline. Selection criteria for the pilot cohort:

- Single-specialty, single-hospital requests (no multi-hospital ambiguity)
- Hospitals with rich historical preference data in the nurse profile database (reduces tacit-note ambiguity)
- Routine med-surg or standard ICU RN requests (not specialist OR, cardiac surgery, or neonatal — these have higher classification uncertainty and belong in the later ramp)
- Alternatively: all requests from a single hospital family (e.g., one hospital system with 3–5 facilities) to concentrate calibration signal in a comparable request set

The remaining volume is handled through the existing manual workflow in parallel during the pilot period.

**Review-time classes:** Not all agent-reviewed proposals require the same coordinator effort. The pilot is designed around three review-time classes, to be validated against real coordinator behaviour with Kim:

| Class | Description | Estimated coordinator review time |
|---|---|---|
| Green | High-confidence match; all hard filters passed; hospital preference signal strong; no-show score low | 30–90 seconds — coordinator agrees with top candidate and confirms |
| Yellow | Moderate confidence; one ambiguous criterion (proximity borderline, nurse preference signal weak, hospital preference history sparse) | 3–7 minutes — coordinator reviews ranked list, may adjust rank, confirms an alternate |
| Red | Low confidence or flagged risk: no-show score elevated, credential expiry within 14 days of shift, concurrent reservation conflict, parse_confidence < 0.7 on a required field | 10–20 minutes — coordinator escalates, seeks clarification from hospital or nurse, may resolve manually |

**Coordinator capacity arithmetic for the pilot:** Eight coordinators handling a 50–100 request/day pilot, with a target distribution of 70% Green / 20% Yellow / 10% Red:

- 70 Green cases x 1 minute average = 70 coordinator-minutes
- 20 Yellow cases x 5 minutes average = 100 coordinator-minutes
- 10 Red cases x 15 minutes average = 150 coordinator-minutes
- Total: ~320 coordinator-minutes per day across 8 coordinators = 40 minutes per coordinator per day

This is a manageable addition to existing manual workflow. It does not require coordinators to abandon their current case load; it runs alongside it during calibration. As coordinator review capacity frees up (because the agent is handling the deterministic steps), the pilot volume increases.

**Pilot expansion criteria:** Volume ramps from 50–100/day to 250+/day when:

1. Confidence threshold calibration is stable across at least 200 reviewed decisions
2. Green classification rate confirmed above 60% of pilot volume
3. Coordinator override rate < 5% on reviewed Green-class cases (i.e., coordinator is agreeing with the agent's top candidate > 95% of the time for cases the agent assessed as high-confidence)
4. No critical matching errors (wrong credential class, expired credential passed through) observed in prior 100 decisions
5. Kim (Operations lead) confirms coordinator review workflow integration

Full autonomous submission (Phase 1) for Green-class cases activates only after both the expansion criteria above and the Phase 0-to-Phase 1 transition criteria (Section 1) are met, and only for the pilot slice. Full-network autonomy is a subsequent phase beyond the 8-week engagement.

---

## 2. System Components

The architecture distinguishes **agents** (components requiring LLM-based contextual reasoning over ambiguous inputs) from **deterministic services** (components implementable as conventional code — filters, state machines, API integrations). Only components where a rule engine genuinely cannot determine outcomes are designed as agents.

---

### Agent 1 — Intake Parser (LLM Agent)

| Field | Value |
|---|---|
| **Purpose** | Extract structured shift requirements from raw free-text ServiceNow entries |
| **Trigger** | New item enters ServiceNow queue (via API polling or webhook) |
| **Inputs** | Raw free-text from ServiceNow record: hospital ID, request text, timestamps |
| **Outputs** | Structured shift record: `{hospital_id, shift_date, shift_start_time, shift_duration_hours, required_credential_classes: [list], specialty, location, priority_flag, parse_confidence: float, unresolved_fields: [list]}` |
| **Why an agent, not code** | Hospital requests are unstructured natural language with inconsistent terminology. "ICU RN with ACLS", "intensive care nurse, advanced cardiac life support cert", "need cardiac-certified RN for unit 4B" all mean the same credential profile. Hospitals use abbreviations, slang, implicit references to prior requests ("same as last Tuesday"). A regex/NER pipeline cannot generalize across this variation — it requires language understanding that maps free-text intent to a structured credential taxonomy. This is the core NLP problem where an LLM earns its place. |
| **Failure mode** | Low parse_confidence on required_credential_classes → escalate to coordinator for manual clarification before matching begins |
| **Autonomy level** | Acts + Human Notified (parse result logged; coordinator alerted if parse_confidence < 0.7 on any required field) |

---

### Agent 2 — Matching Agent (LLM Agent)

| Field | Value |
|---|---|
| **Purpose** | Rank eligible nurses against a parsed shift record using multi-criteria contextual reasoning where factors interact non-linearly and context changes the weight of each factor |
| **Trigger** | Intake Parser produces a high-confidence shift record (parse_confidence >= 0.7 on all required fields) AND Credential Validity Filter has pre-filtered the candidate pool |
| **Inputs** | Structured shift record (Agent 1); pre-filtered nurse pool (after Credential Validity Filter); nurse database (availability, proximity, preferences, quality scores, no-show history, free-text hospital notes) |
| **Outputs** | Ranked candidate list: `{nurse_id, overall_match_score, availability_confirmed: bool, proximity_score, preference_alignment_score, quality_score, no_show_risk_score, reasoning_trace: string, confidence: float}` |
| **Why an agent, not code — Decision D1** | **Quality-preference-risk trade-off under incomplete information:** Hospital has a standing preference for Nurse A (high quality score from 12 past placements). But Nurse A has a pattern: 3 of her last 5 Friday shifts at this hospital resulted in late arrivals (not no-shows, but a 40-min delay pattern visible in coordinator notes). Nurse B has slightly lower quality score but perfect attendance history at this hospital. A weighted scoring formula ranks A above B uniformly. The agent must reason over the interaction between quality, temporal patterns, and hospital-specific soft signals — and produce a traceable decision that explains why B is preferred in this instance despite lower aggregate score. The reasoning changes case-by-case; a fixed formula cannot capture it. |
| **Why an agent, not code — Decision D2** | **Tacit hospital preference interpretation from free-text notes:** Hospital notes contain unstructured coordinator annotations: "Don't send Johnson again — OR team doesn't like her pace", "Hospital B prefers nurses who've done their specific charting system (Epic Rover)." These notes are not structured flags — they are natural-language context that changes the candidate ranking per hospital. The agent must parse and apply these informal signals. A query engine cannot interpret "doesn't like her pace" as a disqualification factor. |
| **Why an agent, not code — Decision D3** | **Cross-request priority arbitration under concurrency:** Nurse X is the top match for Hospital A (routine shift, $45/hr) and Hospital B (urgent 6-hour gap, high-value contract hospital, relationship at risk after last no-show). Allocating X to B and finding a slightly worse match for A maximizes business outcome. But "which hospital relationship is at greater risk" is not a queryable field — it requires reasoning over recent submission history, rejection frequency, and coordinator annotations about the relationship state. A rule engine would need pre-computed priority ranks that don't exist. |
| **Failure mode** | No candidates above minimum threshold → escalate to coordinator immediately; do not submit an empty proposal |
| **Autonomy level** | Proposes + Human Approves (Phase 0); Acts + Human Notified above confidence threshold, pilot slice only (Phase 1) |

---

### Credential Validity Filter (Deterministic Service — not an agent)

| Field | Value |
|---|---|
| **Purpose** | Hard-filter the nurse candidate pool: remove any nurse whose required credential expires before or on the shift date |
| **Trigger** | Runs after Intake Parser produces a shift record; filters the candidate pool before it reaches the Matching Agent |
| **Implementation** | Conventional code: `WHERE credential_expiry_date > shift_date` per required credential class. No LLM, no reasoning, no exceptions. Pure date comparison against structured database fields. |
| **Inputs** | Nurse profile (credential expiry dates per credential class); shift record (shift_date, required_credential_classes) |
| **Outputs** | Filtered candidate pool: nurses who pass all credential validity checks. Fail log per excluded nurse with reason. |
| **Why NOT an agent** | This is a binary date comparison — exactly the kind of operation where deterministic code is faster, cheaper, and more reliable than any reasoning system. No ambiguity exists: a credential is either valid on the shift date or it is not. The architecture explicitly prevents any agent from overriding this filter (see ADR-02). |
| **Failure mode** | Credential data is stale (expiry date not updated in profile) → false pass. Mitigation: alert if credential has not been re-verified within its required schedule window (R5 in D2). |

---

### Submission Service (Deterministic Service — not an agent)

| Field | Value |
|---|---|
| **Purpose** | Format and send a hospital proposal for the selected nurse candidate via the appropriate submission channel |
| **Trigger** | Phase 0: Coordinator confirms a candidate from Agent 2's ranked list. Phase 1: Agent 2 produces a candidate above confidence threshold (pilot slice only). |
| **Implementation** | Conventional code: template-based proposal formatting, API call or email send, logging. The proposal content is determined upstream by the Matching Agent's selection; submission is a mechanical act. |
| **Inputs** | Selected nurse record (from Agent 2); shift record (from Agent 1); hospital submission channel configuration |
| **Outputs** | Formatted proposal sent to hospital; submission record logged: `{submission_id, hospital_id, shift_id, nurse_id, submitted_at, confidence_at_submission, submission_channel, coordinator_reviewed: bool}` |
| **Why NOT an agent** | Formatting a proposal and sending it via a configured channel is deterministic. The decision of which nurse to propose is made by Agent 2. The submission service executes that decision — it does not reason about it. |
| **Failure mode** | Submission channel failure → retry with backoff (3 attempts); escalate to coordinator if retries fail |

---

### Concurrency State Machine (Deterministic Service — not an agent)

| Field | Value |
|---|---|
| **Purpose** | Track nurse reservation state across all in-flight submissions; execute withdrawal when a hospital confirms |
| **Trigger** | Events: (a) new submission created → register nurse as in-flight for that hospital; (b) hospital confirmation received → execute withdrawal from all other in-flight submissions for that nurse |
| **Implementation** | Event-driven state machine. State transitions are deterministic: `IN_FLIGHT → CONFIRMED` (for winning hospital) and `IN_FLIGHT → WITHDRAWN` (for all others). Withdrawal notification sent automatically. |
| **Inputs** | Submission state store: all open submissions per nurse; hospital confirmation events |
| **Outputs** | State transitions: `{nurse_id, confirmed_for: hospital_id, withdrawn_from: [list], withdrawn_at: timestamp}`. Triggers nurse notification for the confirmed shift. |
| **Why NOT an agent** | State tracking and withdrawal are deterministic: hospital confirms → withdraw nurse from all other in-flight submissions → notify. No ambiguity, no reasoning. The decision about what to do after withdrawal (re-submit next candidate for affected hospitals) is routed back to Agent 2 as a new matching request for that hospital's still-open shift. |
| **Failure mode** | Confirmation event missed → duplicate submission state. Mitigation: daily reconciliation of confirmed shifts against open submissions; coordinator review queue for unreconciled cases. |

---

### Escalation Queue (Deterministic Service with configurable rules — not an agent)

| Field | Value |
|---|---|
| **Purpose** | Collect escalation signals from all pipeline components; present a prioritised coordinator dashboard |
| **Trigger** | Any component produces an escalation signal: low parse confidence, below-threshold match score, no-show risk flag, submission failure, no qualifying candidates |
| **Implementation** | Rule-based priority scoring: `priority = f(shift_urgency, hospital_tier, signal_type, wait_time)`. Configurable weights tuned by Operations (Kim) during Phase 0. Standard dashboard UI — not an LLM. |
| **Inputs** | Escalation signals with metadata (shift_date, hospital_id, signal_type, timestamp) |
| **Outputs** | Prioritised queue for coordinator dashboard; SLA alerts if cases exceed wait thresholds |
| **Why NOT an agent** | Priority queue ordering by multiple weighted factors is a solved problem in conventional software (multi-key sort with configurable weights). No natural-language interpretation, no ambiguity in the signals, no reasoning required. A coordinator can reorder manually if they disagree with the calculated priority. |

---

## 3. Pipeline Flow

```
ServiceNow Queue
      │
      ▼
┌─────────────────────────────────────┐
│  AGENT 1: Intake Parser (LLM)       │  <- contextual NL parsing
└─────────────────────────────────────┘
  ├─ parse_confidence < 0.7 → [Escalation Queue] → Coordinator clarifies
  └─ parse_confidence >= 0.7
         │
         ▼
┌─────────────────────────────────────┐
│  Credential Validity Filter (CODE)  │  <- deterministic: expiry_date > shift_date
└─────────────────────────────────────┘
   (removes non-qualifying nurses from candidate pool)
         │
         ▼
┌─────────────────────────────────────┐
│  AGENT 2: Matching Agent (LLM)      │  <- contextual multi-criteria reasoning
└─────────────────────────────────────┘
  ├─ no qualifying candidates → [Escalation Queue] → Coordinator handles
  ├─ confidence < threshold → [Escalation Queue] → Coordinator reviews & approves
  └─ confidence >= threshold (Phase 1, pilot slice only)
         │
         ▼
┌─────────────────────────────────────┐
│  Submission Service (CODE)          │  <- deterministic: format + send
└─────────────────────────────────────┘
  ├─ submission failure → [Escalation Queue] → Coordinator manual fallback
  └─ submission success
         │
         ▼
┌─────────────────────────────────────┐
│  Concurrency State Machine (CODE)   │  <- deterministic: state tracking + withdrawal
└─────────────────────────────────────┘
  ├─ hospital confirms → withdraw nurse from competing submissions
  │        └─ re-trigger Agent 2 for affected hospitals (new matching request)
  └─ no-show alert from hospital → [Escalation Queue] → Coordinator + update history
         │
         ▼
Nurse notification (SMS/email, existing channel)
```

**Legend:** `(LLM)` = agent requiring contextual reasoning; `(CODE)` = deterministic service implemented as conventional software.

---

## 4. Delegation Archetypes by Workflow Step

| Workflow step | Component type | Archetype | Rationale |
|---|---|---|---|
| Free-text request parsing | LLM Agent | Agent-led, human oversight on low confidence | Natural language understanding required — hospital terminology varies, implicit references cannot be resolved by regex/NER. Agent surfaces uncertainty via parse_confidence; coordinator only sees flagged cases. |
| Credential validity check | Deterministic code | Fully automated, no override path | Binary date comparison. No reasoning, no ambiguity, no agent needed. Code runs in milliseconds. Override requires explicit coordinator + compliance lead authorization (logged). |
| Multi-criteria nurse ranking | LLM Agent | Proposes + Human Approves (Phase 0) / Agent-led above threshold, pilot slice only (Phase 1) | This is where agentic reasoning earns its place: factors interact non-linearly (quality x risk x tacit preference x temporal patterns), context changes weights per case, and free-text hospital notes require NL interpretation. A fixed formula cannot capture the variability that senior coordinators handle through 10+ years of tacit knowledge. |
| Proposal formatting and submission | Deterministic code | Fully automated (executes agent's decision) | Template application + API call. The decision is upstream (Agent 2). Submission itself requires no reasoning. |
| Nurse concurrency state management | Deterministic code | Fully automated, event-driven | State machine: confirmation event → withdraw from other hospitals. No ambiguity in state transitions. Downstream effect (re-matching for affected hospitals) routes back to Agent 2 as a new request. |
| Escalation queue prioritisation | Deterministic code | Rule-based priority, human decides | Weighted sort on configurable factors (urgency x hospital tier x signal type). Coordinators can reorder. No NL interpretation, no ambiguity — just multi-key sorting with tunable weights. |
| No-show handling | Human-led, system-assisted | Coordinator manages communication; system updates nurse history | When a hospital reports a no-show, the Concurrency State Machine updates records and the Escalation Queue surfaces the open shift to coordinators. Agent 2 is re-triggered for the now-open shift. |

---

## 5. Architecture Decision Records

### ADR-01: Confidence-threshold routing vs. full automation

**Decision:** Route matching proposals through a confidence threshold. Proposals above the threshold are auto-submitted in Phase 1. Proposals below the threshold are escalated to coordinator review. Phase 1 autonomous submission is bounded to the pilot slice — it is not extended to the full network within the 8-week engagement.

**Context:** Marcus wants maximum automation ("my goal is to automate as much as possible") but acknowledged concern about accuracy. The prior recommendation engine made "too many mistakes" and staff didn't trust it. A fully autonomous system that submits all proposals risks repeating that failure. A fully human-reviewed system does not achieve the throughput required by AR-2.

**Alternatives considered:**

| Alternative | Why rejected |
|---|---|
| **Full automation from day one** | High risk: accuracy not yet validated against real requests; matching model calibrated on historical patterns without Kim's input. If the first batch has high mismatch rates, coordinator trust collapses and adoption fails — replicating the recommendation engine outcome. |
| **Full coordinator review permanently** | Does not achieve AR-2 (< 10 min time-to-first-proposal). Improves coordinator speed slightly (better tools) but does not transform throughput. Fails the architectural requirement. |
| **Rule-based threshold (e.g., match score > 0.8)** | A static rule-based threshold cannot account for different request types. A routine ICU RN match is simpler than a specialized OR tech request; the same numeric threshold means different things across case types. The agent calibrates thresholds per context, not per global rule. |
| **Full-network autonomy at Week 6** | Phase 1 autonomy at Week 6 is for the pilot slice only. Extending autonomous submission to all 960 daily decisions before the pilot demonstrates stable override rates, callback rates, and parse escalation rates would be premature. The pilot boundary is a deliberate risk control, not a capability limitation. |

**Decision rationale:** The confidence-threshold model with a pilot-bounded Phase 1 provides an adoption path (start in full-review, earn autonomy through demonstrated accuracy) and a risk dial (lower the threshold → more human review → fewer errors; raise it → more automation → higher throughput). The pilot boundary ensures that when MedFlex's board is told "we are running autonomous submission," the statement is accurate and bounded — a 50–100 case/day pilot is a credible proof-of-mechanism, and "full network" is the validated expansion phase. It directly addresses scepticism about the recommendation engine by making accuracy demonstrable before autonomy is extended.

**Consequences:**
- Positive: Coordinator trust built incrementally; errors caught before autonomous mode is enabled; confidence threshold is evidence-based.
- Positive: Board-presentable metrics from pilot slice are honest — they represent validated autonomous submission on a controlled cohort, not extrapolated projections.
- Negative: Phase 0 (transition criteria not yet met) does not yet deliver the full speed improvement. Marcus may push back on this timeline (see risk R7 in D2).
- Negative: Threshold calibration requires coordinator engagement in the calibration window (Weeks 3–5 target). If coordinators are disengaged or uncooperative, calibration stalls.
- Negative: Pilot slice autonomy is not full-network autonomy. Marcus must understand this explicitly: the Week 6 milestone demonstrates mechanism, not scale.

**Revisitation conditions:**
- Revisit if coordinator confidence in agent accuracy exceeds 90% on reviewed cases within Phase 0 → accelerate Phase 1 transition (criteria still required; timeline may compress)
- Revisit if no-show rate increases in Phase 1 → lower confidence threshold or add no-show risk as a blocking factor at the threshold boundary
- Revisit if Marcus's board timeline compresses to 6 weeks → negotiate a narrower Phase 0 scope (e.g., only test on one hospital or one request type before enabling Phase 1); document explicitly that shorter calibration window increases initial error rate risk
- Revisit pilot slice scope if initial cohort Green rate is below 40% → cohort selection criteria need revision before expanding pilot volume

---

### ADR-02: In-process credential check vs. delegated to compliance system

**Decision:** Credential validity checking is embedded as a hard filter (Credential Validity Filter) within the matching pipeline, not delegated to the compliance team as a separate workflow step.

**Context:** Marcus said "compliance is a separate team and not an issue for coordinators." However, discovery revealed that coordinators currently check credential validity on the nurse profile card as part of every matching decision. [CONTRADICTION C2 from discovery-results.md.] The credential validity check is not separate from matching — it is a gate condition within matching. If we defer it to a separate system or team, we introduce latency that prevents achieving AR-2. If we skip it, we risk proposing non-compliant nurses to hospitals.

**Alternatives considered:**

| Alternative | Why rejected |
|---|---|
| **Delegate to compliance team as a pre-matching step** | Introduces a synchronous dependency on Linda's team for every matching decision. Response time is minutes to hours; AR-2 is 10 minutes total. This design cannot meet the speed target. |
| **Delegate as an async post-matching validation** | Agent submits proposal; compliance team validates after submission. If a credential issue is found, proposal must be recalled. This is worse than the current state — it introduces errors into the hospital's view of our proposal quality and creates reputational risk. |
| **Rely on the periodic compliance re-verification schedule alone** | The scheduled re-verification maintains credential records over time. But it does not guarantee the credential is valid on a specific future shift date — especially if the re-verification falls due between now and the shift date. The in-process check must evaluate: is credential X valid on shift date, not just "is the credential currently active." |

**Decision rationale:** The credential validity check is a fast, deterministic operation against data that already exists in the nurse profile. It takes milliseconds to evaluate. Embedding it as a hard filter (Credential Validity Filter) is architecturally cleaner, faster, and safer than any alternative. The design explicitly prevents any other agent from routing around it.

**Consequences:**
- Positive: Credential mismatch proposals are eliminated before submission; M3 target is achievable through architecture, not through coordinator vigilance.
- Positive: Compliance team workload is unaffected — they continue managing re-verification; our agent reads the output of their work.
- Negative: If credential data in the nurse profile is stale (credential lapses but profile is not updated promptly), Credential Validity Filter will produce false passes. This is R5 in D2 and requires validation with Linda on the update cadence.
- Negative: Marcus may initially resist paying for "compliance work" in the matching pipeline, having framed compliance as a separate team's problem. The response: we are not doing compliance work — we are reading compliance data. The check is equivalent to what coordinators do today when they look at the nurse profile card.

**Revisitation conditions:**
- Revisit if Linda confirms that credential data updates in the profile card are automated and real-time → Credential Validity Filter is highly reliable; no change needed.
- Revisit if credential update lag is > 48 hours → add an alert on the nurse profile card: "credential re-verification due within X days" to surface risk before it becomes a failed filter.
- Revisit if state regulatory databases expose an API → consider supplementing profile card data with a direct regulatory lookup for high-stakes credential classes.

---

## 6. Runbook — Hospital Callback Handling

This section defines the operational protocol when a hospital contacts MedFlex after a proposal has been submitted. The agent architecture changes MedFlex's submission speed, which means hospital callbacks (rejections, no-shows, errors) arrive faster and in higher volume than today. Without a defined callback protocol, the coordinator team's exception-handling layer degrades under load.

This runbook applies in Phase 0 and Phase 1. It is an operational commitment, not a software component. The agent surfaces the relevant data; the coordinator executes the response.

---

### 6.1 Callback Trigger Classes

| Class | Trigger | Definition |
|---|---|---|
| H1 | Hospital rejects proposal | Hospital responds to MedFlex's submitted proposal with an explicit rejection ("we need a different nurse", "this credential doesn't meet our requirement", "we already filled this shift") |
| H2 | Hospital reports no-show | Hospital calls or emails to report that the assigned nurse did not appear for the shift or arrived more than 30 minutes late |
| H3 | MedFlex error or bad data | Hospital identifies a factual error in the submitted proposal (wrong shift date, incorrect credential listed, nurse unavailable at time of submission) |
| H4 | Submission channel failure | Proposal was not received by hospital (email bounce, portal submission error, hospital did not receive notification within expected window) |

---

### 6.2 Per-Class Response Protocol

**H1 — Hospital rejects proposal**

| Step | Detail |
|---|---|
| **Owner** | Coordinator of record for the original submission (assigned from the rotating roster at submission time) |
| **Target response time** | Acknowledge within 15 minutes of rejection receipt; submit alternate within 30 minutes |
| **What the coordinator does** | (1) Open the original matching record in the coordinator dashboard; (2) Agent 2 is automatically re-triggered with the rejected nurse excluded and the rejection reason logged; (3) Coordinator reviews the next-ranked candidate from the refreshed proposal list; (4) Coordinator calls or emails the hospital contact (not a dashboard action — actual outbound communication) to confirm the alternate will be submitted; (5) Submits the alternate via the Submission Service |
| **Agent pre-load** | When H1 is received, the system automatically pre-populates the alternate candidate list in the coordinator's dashboard before the coordinator opens the case. Coordinator should not need to wait for Agent 2 to re-run. |

**H2 — Hospital reports no-show**

| Step | Detail |
|---|---|
| **Owner** | Coordinator of record on the shift (from the roster) |
| **Target response time** | Acknowledge no-show with hospital within 10 minutes; present an emergency alternate within 1 hour |
| **What the coordinator does** | (1) Concurrency State Machine automatically marks the original nurse as no-show and releases her reservation state; (2) Agent 2 is automatically re-triggered for the open shift as an urgent request (elevated priority in the Escalation Queue); (3) Coordinator calls the hospital contact directly (phone, not email — H2 is a live operational gap, not an async matter) to acknowledge and provide a timeline for the alternate; (4) Coordinator reviews the re-triggered match result and submits; (5) No-show incident is logged against the nurse's profile, updating her no-show history for future matching |
| **Escalation** | If no qualified alternate is available within 45 minutes, coordinator calls Marcus or the operations lead for manual resolution |

**H3 — MedFlex error or bad data**

| Step | Detail |
|---|---|
| **Owner** | Coordinator of record, with IT (Aaron) looped in if the error is data-layer (stale credential, wrong shift date from ServiceNow) |
| **Target response time** | Acknowledge with hospital within 15 minutes; corrected submission or retraction within 30 minutes |
| **What the coordinator does** | (1) Coordinator reviews the original submission record and identifies whether the error is in the intake parse, the nurse database, or the submission template; (2) If parse error: escalate to Intake Parser reparse with coordinator correction; (3) If nurse database error: notify Aaron and flag the nurse record for manual correction; (4) Call or email the hospital contact to apologize and provide the corrected information directly — not just through the proposal system; (5) Log the error class and root cause in the incident log |
| **Kill-switch trigger** | If the same error class (e.g., expired credential passed through, wrong shift date) appears in 3 or more submissions within a 24-hour window, the pilot's auto-submit capability is paused immediately. No further auto-submissions proceed until the defect is identified and a fix is confirmed. Coordinator of record escalates to operations lead (Kim) and the FDE team. Manual review resumes for all cases until auto-submit is restored. |

**H4 — Submission channel failure**

| Step | Detail |
|---|---|
| **Owner** | Submission Service (automated retry first); coordinator if retries fail |
| **Target response time** | Automated retry within 3 minutes; coordinator notification if 3 retries fail; manual re-submission within 15 minutes |
| **What the coordinator does** | (1) Submission Service automatically retries 3 times with exponential backoff; (2) If retries fail, coordinator receives an escalation alert with the full proposal pre-loaded; (3) Coordinator manually re-submits via the hospital's known alternate channel (direct email to hospital contact, not portal); (4) Logs the channel failure for Aaron to investigate |

---

### 6.3 Monday Morning Queue Protocol

The start of the business week concentrates callbacks and unresolved Friday cases. Without a structured protocol, coordinators inherit an unordered pile on Monday mornings.

**Queue sort order (automated by the Escalation Queue at 7:00am Monday):**

1. H2 cases (no-shows from the weekend) — sorted by shift date ascending, hospital tier descending
2. H1 cases where no alternate was submitted before end-of-day Friday — sorted by SLA breach risk (time since rejection x hospital tier)
3. H3 cases pending data correction — sorted by severity (credential error > shift date error > template error)
4. H4 channel failures unresolved since Friday — sorted by time in queue
5. Standard escalation queue (below-threshold matches, new requests)

**Coordinator execution order:** Coordinators work the queue in order, top to bottom. They do not self-select cases. The coordinator of record for a pre-existing callback (H1–H3) owns it regardless of queue position — their dashboard shows their assigned cases at the top.

**Agent pre-loading on Monday open:** When the queue sorts at 7:00am, Agent 2 pre-runs alternate candidate lists for all H1 and H2 cases outstanding. When the coordinator opens the case at 8am or 9am, the alternate list is already populated. Response time from queue-open to hospital call is minimised.

---

## 7. Key Assumptions and Open Design Questions

| Assumption / Question | Confidence | Design dependency | Resolution path |
|---|---|---|---|
| ServiceNow API supports programmatic retrieval of free-text request records | Medium — confirmed API exists, schema unconfirmed | Intake Parser cannot be built without this | Aaron, Week 1 |
| Nurse database exposes a read API or is query-accessible from the system layer | Medium | Matching Agent and Credential Validity Filter cannot be built without this | Aaron, Week 1 |
| The nurse profile card field for credential expiry date is machine-readable and reliably updated | Low | Credential Validity Filter correctness depends on this | Linda + Aaron, Week 1 |
| Confidence threshold for autonomous submission (Phase 1) will be set through Phase 0 calibration | Medium — process defined; value not yet known | ADR-01 transition depends on this | Calibrate from Phase 0 data across minimum 100 reviewed decisions; present to Marcus for sign-off before Phase 1 activates |
| Quality score per nurse-hospital pair is available in the database and is reliable | Medium — Marcus said "trust me, it's reliable" | Matching Agent's D1/D2 decision points depend on it | Validate with Kim; sample historical quality scores against real hospital acceptance/rejection outcomes |
| No-show history per nurse is available and queryable | High — implied by Marcus's comment on offboarding repeated no-shows | Matching Agent's no-show risk scoring depends on it | Confirm schema with Aaron |
| Concurrent submission management requires a new state store (no existing locking mechanism in the nurse database) | High — this is new logic | Concurrency State Machine must own this state; no existing system maintains it | Build new state store in Week 5 |
| The confidence threshold boundary must be approved by Marcus, not decided by the FDE alone | High | ADR-01 consequences require Marcus sign-off | Present threshold calibration results to Marcus at the Phase 0-to-Phase 1 readiness review |
| The pilot slice (50–100 cases/day, one hospital family or routine med-surg) is representative enough to calibrate confidence thresholds for broader request types | Medium | If the pilot cohort is systematically easier than the broader network, Phase 1 thresholds will be over-optimistic | Monitor Green/Yellow/Red distribution vs. the full manual queue; if pilot cohort is anomalously easy, expand cohort selection criteria before Phase 1 |
| The hospital callback protocol (Section 6) can be absorbed by the existing coordinator roster in Phase 0 without additional headcount | Medium | If callback volume from the pilot exceeds coordinator capacity, Phase 0 creates net negative throughput | Track H1–H4 callback volume per week during pilot; if > 15 callbacks/day sustained, escalate to Marcus for resource review |
