# 03 — Agentic Solution Architecture
# MedFlex Engagement — Gate 3

> Status: Draft v1.0 — 2026-05-12 (Thursday EOD interim)
> Source material: Gate3-Participant-Pack.md, discovery-results.md, 01-problem-framing.md, 02-intake-scope.md
> Author: Denis Yakovlev

---

## 1. Architecture Overview

The MedFlex agentic system transforms shift matching from a serial, human-initiated workflow into a parallel, agent-driven pipeline where the human coordinator's role shifts from decision-maker to exception handler.

**Design principle:** Agents are the mechanism of throughput, not a feature label on a deterministic system. The matching decision requires contextual reasoning that a rule engine cannot reach — weighing credential validity against availability against quality score against hospital preference against nurse preference, in the presence of concurrent multi-hospital submissions, while surfacing only the cases where that reasoning is genuinely uncertain.

**Two-phase autonomy ramp:**

| Phase | Weeks | Autonomy posture | Human role |
|---|---|---|---|
| Phase 0 — Coordinator review mode | 1–4 | Agent produces ranked proposals; coordinator confirms every submission | Coordinator validates all agent outputs; calibrates confidence thresholds from real decisions |
| Phase 1 — Confidence-routed autonomy | 5–8 | High-confidence proposals (≥ threshold) auto-submit; below-threshold cases escalate to coordinator | Coordinator handles escalated cases; monitors no-show flags and override queue |

The threshold for Phase 1 autonomous submission is **not set in this document**. It must be calibrated with coordinators in Phase 0 using real decision data, then presented to Marcus for sign-off with a consequences framework. (See ADR-01.)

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
| **Trigger** | Intake Parser produces a high-confidence shift record (parse_confidence ≥ 0.7 on all required fields) AND Credential Validity Filter has pre-filtered the candidate pool |
| **Inputs** | Structured shift record (Agent 1); pre-filtered nurse pool (after Credential Validity Filter); nurse database (availability, proximity, preferences, quality scores, no-show history, free-text hospital notes) |
| **Outputs** | Ranked candidate list: `{nurse_id, overall_match_score, availability_confirmed: bool, proximity_score, preference_alignment_score, quality_score, no_show_risk_score, reasoning_trace: string, confidence: float}` |
| **Why an agent, not code — Decision D1** | **Quality-preference-risk trade-off under incomplete information:** Hospital has a standing preference for Nurse A (high quality score from 12 past placements). But Nurse A has a pattern: 3 of her last 5 Friday shifts at this hospital resulted in late arrivals (not no-shows, but a 40-min delay pattern visible in coordinator notes). Nurse B has slightly lower quality score but perfect attendance history at this hospital. A weighted scoring formula ranks A above B uniformly. The agent must reason over the *interaction* between quality, temporal patterns, and hospital-specific soft signals — and produce a traceable decision that explains *why* B is preferred in this instance despite lower aggregate score. The reasoning changes case-by-case; a fixed formula cannot capture it. |
| **Why an agent, not code — Decision D2** | **Tacit hospital preference interpretation from free-text notes:** Hospital notes contain unstructured coordinator annotations: "Don't send Johnson again — OR team doesn't like her pace", "Hospital B prefers nurses who've done their specific charting system (Epic Rover)." These notes are not structured flags — they are natural-language context that changes the candidate ranking per hospital. The agent must parse and apply these informal signals. A query engine cannot interpret "doesn't like her pace" as a disqualification factor. |
| **Why an agent, not code — Decision D3** | **Cross-request priority arbitration under concurrency:** Nurse X is the top match for Hospital A (routine shift, $45/hr) and Hospital B (urgent 6-hour gap, high-value contract hospital, relationship at risk after last no-show). Allocating X to B and finding a slightly worse match for A maximizes business outcome. But "which hospital relationship is at greater risk" is not a queryable field — it requires reasoning over recent submission history, rejection frequency, and coordinator annotations about the relationship state. A rule engine would need pre-computed priority ranks that don't exist. |
| **Failure mode** | No candidates above minimum threshold → escalate to coordinator immediately; do not submit an empty proposal |
| **Autonomy level** | Proposes + Human Approves (Phase 0); Acts + Human Notified above confidence threshold (Phase 1) |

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
| **Trigger** | Phase 0: Coordinator confirms a candidate from Agent 2's ranked list. Phase 1: Agent 2 produces a candidate above confidence threshold. |
| **Implementation** | Conventional code: template-based proposal formatting, API call or email send, logging. The proposal content is determined upstream by the Matching Agent's selection; submission is a mechanical act. |
| **Inputs** | Selected nurse record (from Agent 2); shift record (from Agent 1); hospital submission channel configuration |
| **Outputs** | Formatted proposal sent to hospital; submission record logged: `{submission_id, hospital_id, shift_id, nurse_id, submitted_at, confidence_at_submission, submission_channel, coordinator_reviewed: bool}` |
| **Why NOT an agent** | Formatting a proposal and sending it via a configured channel is deterministic. The *decision* of which nurse to propose is made by Agent 2. The submission service executes that decision — it does not reason about it. |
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
| **Why NOT an agent** | State tracking and withdrawal are deterministic: hospital confirms → withdraw nurse from all other in-flight submissions → notify. No ambiguity, no reasoning. The *decision* about what to do after withdrawal (re-submit next candidate for affected hospitals) is routed back to Agent 2 as a new matching request for that hospital's still-open shift. |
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
│  AGENT 1: Intake Parser (LLM)       │  ← contextual NL parsing
└─────────────────────────────────────┘
  ├─ parse_confidence < 0.7 → [Escalation Queue] → Coordinator clarifies
  └─ parse_confidence ≥ 0.7
         │
         ▼
┌─────────────────────────────────────┐
│  Credential Validity Filter (CODE)  │  ← deterministic: expiry_date > shift_date
└─────────────────────────────────────┘
   (removes non-qualifying nurses from candidate pool)
         │
         ▼
┌─────────────────────────────────────┐
│  AGENT 2: Matching Agent (LLM)      │  ← contextual multi-criteria reasoning
└─────────────────────────────────────┘
  ├─ no qualifying candidates → [Escalation Queue] → Coordinator handles
  ├─ confidence < threshold → [Escalation Queue] → Coordinator reviews & approves
  └─ confidence ≥ threshold (Phase 1 only)
         │
         ▼
┌─────────────────────────────────────┐
│  Submission Service (CODE)          │  ← deterministic: format + send
└─────────────────────────────────────┘
  ├─ submission failure → [Escalation Queue] → Coordinator manual fallback
  └─ submission success
         │
         ▼
┌─────────────────────────────────────┐
│  Concurrency State Machine (CODE)   │  ← deterministic: state tracking + withdrawal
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
| Free-text request parsing | **LLM Agent** | Agent-led, human oversight on low confidence | Natural language understanding required — hospital terminology varies, implicit references cannot be resolved by regex/NER. Agent surfaces uncertainty via parse_confidence; coordinator only sees flagged cases. |
| Credential validity check | **Deterministic code** | Fully automated, no override path | Binary date comparison. No reasoning, no ambiguity, no agent needed. Code runs in milliseconds. Override requires explicit coordinator + compliance lead authorization (logged). |
| Multi-criteria nurse ranking | **LLM Agent** | Proposes + Human Approves (Phase 0) / Agent-led above threshold (Phase 1) | This is where agentic reasoning earns its place: factors interact non-linearly (quality × risk × tacit preference × temporal patterns), context changes weights per case, and free-text hospital notes require NL interpretation. A fixed formula cannot capture the variability that senior coordinators handle through 10+ years of tacit knowledge. |
| Proposal formatting & submission | **Deterministic code** | Fully automated (executes agent's decision) | Template application + API call. The *decision* is upstream (Agent 2). Submission itself requires no reasoning. |
| Nurse concurrency state management | **Deterministic code** | Fully automated, event-driven | State machine: confirmation event → withdraw from other hospitals. No ambiguity in state transitions. Downstream effect (re-matching for affected hospitals) routes back to Agent 2 as a new request. |
| Escalation queue prioritisation | **Deterministic code** | Rule-based priority, human decides | Weighted sort on configurable factors (urgency × hospital tier × signal type). Coordinators can reorder. No NL interpretation, no ambiguity — just multi-key sorting with tunable weights. |
| No-show handling | **Human-led, system-assisted** | Coordinator manages communication; system updates nurse history | When a hospital reports a no-show, the Concurrency State Machine updates records and the Escalation Queue surfaces the open shift to coordinators. Agent 2 is re-triggered for the now-open shift. |

---

## 5. Architecture Decision Records

### ADR-01: Confidence-threshold routing vs. full automation

**Decision:** Route matching proposals through a confidence threshold. Proposals above the threshold are auto-submitted in Phase 1. Proposals below the threshold are escalated to coordinator review.

**Context:** Marcus wants maximum automation ("my goal is to automate as much as possible") but acknowledged concern about accuracy. The prior recommendation engine made "too many mistakes" and staff didn't trust it. A fully autonomous system that submits all proposals risks repeating that failure. A fully human-reviewed system does not achieve the throughput required by AR-2.

**Alternatives considered:**

| Alternative | Why rejected |
|---|---|
| **Full automation from day one** | High risk: accuracy not yet validated against real requests; matching model calibrated on historical patterns without Kim's input. If the first batch has high mismatch rates, coordinator trust collapses and adoption fails — replicating the recommendation engine outcome. |
| **Full coordinator review permanently** | Does not achieve AR-2 (< 10 min time-to-first-proposal). Improves coordinator speed slightly (better tools) but does not transform throughput. Fails the architectural requirement. |
| **Rule-based threshold (e.g., match score > 0.8)** | A static rule-based threshold cannot account for different request types. A routine ICU RN match is simpler than a specialized OR tech request; the same numeric threshold means different things across case types. The agent calibrates thresholds per context, not per global rule. |

**Decision rationale:** The confidence-threshold model provides an adoption path (start in full-review, earn autonomy through demonstrated accuracy) and a risk dial (lower the threshold → more human review → fewer errors; raise it → more automation → higher throughput). It directly addresses Marcus's scepticism by making accuracy demonstrable before autonomy is extended.

**Consequences:**
- Positive: Coordinator trust built incrementally; errors caught before autonomous mode is enabled; confidence threshold is evidence-based.
- Negative: Phase 0 (Weeks 1–4) does not yet deliver the full speed improvement. Marcus may push back on this timeline (see risk R7 in D2).
- Negative: Threshold calibration requires coordinator engagement in Weeks 3–4. If coordinators are disengaged or uncooperative, calibration stalls.

**Revisitation conditions:**
- Revisit if coordinator confidence in agent accuracy exceeds 90% on reviewed cases within Phase 0 → accelerate Phase 1 transition
- Revisit if no-show rate increases in Phase 1 → lower confidence threshold or add no-show risk as a blocking factor at the threshold boundary
- Revisit if Marcus's board timeline compresses to 6 weeks → negotiate a narrower Phase 0 scope (e.g., only test on one hospital or one request type before enabling Phase 1)

---

### ADR-02: In-process credential check vs. delegated to compliance system

**Decision:** Credential validity checking is embedded as a hard filter (Credential Validity Filter) within the matching pipeline, not delegated to the compliance team as a separate workflow step.

**Context:** Marcus said "compliance is a separate team and not an issue for coordinators." However, discovery revealed that coordinators currently check credential validity on the nurse profile card as part of every matching decision. [CONTRADICTION C2 from discovery-results.md.] The credential validity check is not separate from matching — it is a gate condition within matching. If we defer it to a separate system or team, we introduce latency that prevents achieving AR-2. If we skip it, we risk proposing non-compliant nurses to hospitals.

**Alternatives considered:**

| Alternative | Why rejected |
|---|---|
| **Delegate to compliance team as a pre-matching step** | Introduces a synchronous dependency on Linda's team for every matching decision. Response time is minutes to hours; AR-2 is 10 minutes total. This design cannot meet the speed target. |
| **Delegate as an async post-matching validation** | Agent submits proposal; compliance team validates after submission. If a credential issue is found, proposal must be recalled. This is worse than the current state — it introduces errors into the hospital's view of our proposal quality and creates reputational risk. |
| **Rely on the periodic compliance re-verification schedule alone** | The scheduled re-verification maintains credential records over time. But it does not guarantee the credential is valid on a specific future shift date — especially if the re-verification falls due between now and the shift date. The in-process check must evaluate: is credential X valid *on shift date*, not just "is the credential currently active." |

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

## 6. Key Assumptions and Open Design Questions

| Assumption / Question | Confidence | Design dependency | Resolution path |
|---|---|---|---|
| ServiceNow API supports programmatic retrieval of free-text request records | Medium — confirmed API exists, schema unconfirmed | Intake Parser cannot be built without this | Aaron, Week 1 |
| Nurse database exposes a read API or is query-accessible from the system layer | Medium | Matching Agent and Credential Validity Filter cannot be built without this | Aaron, Week 1 |
| The nurse profile card field for credential expiry date is machine-readable and reliably updated | Low | Credential Validity Filter correctness depends on this | Linda + Aaron, Week 1 |
| Confidence threshold for autonomous submission (Phase 1) will be set at 85% | Low — Marcus deferred to FDE | ADR-01 transition depends on this | Calibrate from Phase 0 data; present to Marcus for sign-off by Week 4 |
| Quality score per nurse-hospital pair is available in the database and is reliable | Medium — Marcus said "trust me, it's reliable" | Matching Agent's D1/D2 decision points depend on it | Validate with Kim; sample historical quality scores against real hospital acceptance/rejection outcomes |
| No-show history per nurse is available and queryable | High — implied by Marcus's comment on offboarding repeated no-shows | Matching Agent's no-show risk scoring depends on it | Confirm schema with Aaron |
| Concurrent submission management requires a new state store (no existing locking mechanism in the nurse database) | High — this is new logic | Concurrency State Machine must own this state; no existing system maintains it | Build new state store in Week 5 |
| The confidence threshold boundary must be approved by Marcus, not decided by the FDE alone | High | ADR-01 consequences require Marcus sign-off | Present threshold calibration results to Marcus at Week 4 milestone review |

