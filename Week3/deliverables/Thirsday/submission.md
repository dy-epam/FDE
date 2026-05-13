# 01 — Problem Framing & Success Metrics
## MedFlex Engagement — Gate 3

> Status: Draft v1.0 — 2026-05-12 (Thursday EOD interim)
> Source material: Gate3-Participant-Pack.md, discovery-session-result (Marcus Reyes role-play), discovery-results.md
> Author: Denis Yakovlev

---

## 1. The Stated Request vs. The Real Problem

**Stated request:** *"10x the business without 10x-ing the coordinators — in 8 weeks."*

**What Marcus actually said:** Revenue $14M now, target $200M in two years. That is a 14.3x growth target, not 10x. The "10x" framing is a marketing handle for what is operationally a capacity and speed crisis.

**The real problem:**

> MedFlex cannot compete on speed in a multi-agency market where hospital procurement managers select the first qualified proposal. At 4.2 hours average time-to-fill, MedFlex loses bids before many requests have been picked from the queue. The constraint is not headcount — it is that every matching decision requires a human to manually parse a free-text hospital request, mentally search a nurse database, check credential validity, verify availability, and submit — in serial, one case at a time, across a queue of 120 daily decisions per coordinator.

Speed is the primary competitive lever. Qualification accuracy is the secondary competitive lever. Both are currently bottlenecked by the manual, serial nature of coordinator work.

### 1.1 The two prior AI failures in context

| Failure | Why it failed | Design implication |
|---|---|---|
| Hospital-facing chatbot | Wrong channel — hospitals work with multiple agencies and won't use agency-specific interfaces; email is preferred | Do not change hospital submission channels. This engagement is an internal processing layer. |
| Nurse recommendation engine | Accuracy gaps + insufficient coordinator training + staff fear of job replacement | Accuracy must be measurable before deployment. Coordinators must be positioned as supervisors of the agent, not replaced. Change management is a first-class delivery risk. |

Both failures were solutioning without stakeholder fit. This engagement must solve the bottleneck Marcus named, not add a new interface layer.

---

## 2. "10x Without 10x-ing" Decoded into Architectural Requirements

### 2.1 Capacity arithmetic

| Metric | Current state | Implication |
|---|---|---|
| Coordinators | 8 | [SCENARIO] |
| Decisions per coordinator per day | ~120 | [SCENARIO] |
| Total daily matching capacity | ~960 decisions/day | Derived |
| Revenue target multiplier | 14.3x ($14M → $200M) | [SCENARIO] |
| Coordinator-equivalent capacity required | ~13,700 decisions/day at same match ratio | Derived |
| Growth in headcount Marcus is willing to accept | Modest — prefers to avoid proportional growth; may add staff but not 14x | [DISCOVERY] |

**Architectural requirement AR-1:** The agent system must support at minimum a 10x increase in matching throughput capacity without proportional headcount growth. This means the agent must handle the deterministic and high-confidence portions of the matching decision autonomously, reserving human coordinator time for exception handling and escalation.

### 2.2 Speed arithmetic

| Metric | Current state | Target | Architectural requirement |
|---|---|---|---|
| Average time-to-fill | 4.2 hours | < 1 hour [SCENARIO] | AR-2: Time from request receipt to first qualified proposal sent to hospital must be < 10 minutes for high-confidence matches. Human review must not be the default path. |
| Queue wait time | Variable — requests sit until a coordinator picks them up | Near-zero | AR-3: Agent must process all incoming requests concurrently, not serially. No queue-based waiting for a human to initiate. |
| Coordinator pickup time | Depends on queue depth and coordinator availability | < 1 min for escalated cases | AR-4: Coordinator touchpoint must be exception-only — agent surfaces only cases below confidence threshold or with explicit flags. |

**AR-2 is the most important architectural constraint.** The hospital's decision window is minutes to hours after submitting a request. A system that still takes 4+ hours because a human must confirm each proposal before it goes out will not close the competitive gap.

### 2.3 Matching quality arithmetic

| Metric | Current state | Target | Architectural requirement |
|---|---|---|---|
| Mismatch rate (credential-based portion of 7%) | Unknown exact split | < 2% | AR-5: Credential validation must be a hard filter enforced at machine speed, not a manual check. |
| Mismatch rate (preference/quality-based portion of 7%) | Unknown exact split | < 4% | AR-6: Quality scoring (nurse-hospital historical fit) must be a ranking signal in the matching algorithm, not ignored. |
| No-show rate | 12% | < 6% | AR-7: No-show risk scoring must be a flag in the proposal — both for coordinator review and for multi-hospital submission sequencing. |

### 2.4 Concurrency requirement

Marcus confirmed that MedFlex submits the same nurse to multiple hospitals simultaneously and withdraws from other submissions when one hospital confirms. [DISCOVERY]

**AR-8:** The agent must maintain reservation state per nurse across open submissions. When a hospital confirms, the agent must withdraw that nurse from all other in-flight proposals within seconds. Without this, a confirmed nurse can be double-booked, which generates a no-show MedFlex cannot prevent.

---

## 3. Success Metrics

### 3.1 MedFlex operational metrics

| Metric | Baseline | Target | Measurement method | Owner |
|---|---|---|---|---|
| M1 — Time-to-first-proposal | 4.2 hours average | < 10 minutes for high-confidence matches (> 85% confidence) | Timestamp: request-received → proposal-sent-to-hospital. Logged per request. | Operations (Kim) + IT (Aaron) |
| M2 — Time-to-fill (hospital confirmation) | 4.2 hours | < 1 hour | Timestamp: request-received → hospital-confirmation-received. | Operations (Kim) |
| M3 — Credential mismatch rate | 7% (mixed) | < 2% | Hospital rejection logs, filtered by rejection reason "credential mismatch." Requires classification field in rejection tracking. | Operations (Kim) + Compliance (Linda) |
| M4 — Preference/quality mismatch rate | 7% (mixed) | < 4% | Hospital rejection logs, filtered by "preference / fit" rejection reason. | Operations (Kim) |
| M5 — No-show rate | 12% | < 6% | Incidents where hospital calls to report no-show / total confirmed assignments. | Operations (Kim) |
| M6 — Coordinator supported throughput | ~120 decisions/day/coordinator | ≥ 800 decisions processed/coordinator/day (coordinator handles exceptions only) | Total requests processed / 8 coordinators. Target: ≥ 800 per day within 8 weeks. | Operations (Kim) + FDE team |
| M7 — Coordinator onboarding time | Multiple weeks (training-heavy) | < 3 days to reach operational competence | Days from hire to first unsupervised shift handled. | HR + Operations (Kim) |

### 3.2 Hospital metrics

| Metric | Baseline | Target | Notes |
|---|---|---|---|
| Response time from submission | 4.2 hours | < 1 hour | Directly tracks M2 from hospital's perspective. |
| Proposed-nurse credential pass rate | ~93% (7% mismatch) | > 98% | Hospital-flagged rejections due to credential mismatch. |
| First-proposal acceptance rate | Unknown — no baseline tracked | Establish baseline in Weeks 1–2; then improve | % of proposals where hospital accepts the first nurse offered without requesting alternatives. |

### 3.3 Nurse metrics

| Metric | Baseline | Target | Notes |
|---|---|---|---|
| Notification lead time | 2–3 days | ≥ 2 days (maintain, do not regress) | Marcus confirmed this is currently acceptable. [DISCOVERY] |
| Preference match quality | Not tracked | Track via no-show correlation | Nurses who are well-matched to their preferences should have lower no-show rates. Measure correlation over 90 days. |

### 3.4 8-week delivery milestone metrics

Marcus's framing: *"Tell me what's the best I can get in 8 weeks so I could start getting my money back."* [DISCOVERY]

| Week | Milestone |
|---|---|
| Week 1–2 | ServiceNow integration confirmed; intake parser tested against 50 real historical requests; nurse database schema confirmed with Kim/Aaron |
| Week 3–4 | Matching agent in coordinator-review mode (all proposals require coordinator confirmation); M1 baseline established |
| Week 5–6 | Confidence-threshold routing active; high-confidence proposals (> 85%) submitted autonomously; M1 target achievable for routine cases |
| Week 7–8 | Concurrency state management live; no-show risk scoring active; M5 baseline established; coordinator load monitoring active |

---

## 4. The Problem Frame for Architecture

The problem is not "build an AI assistant for coordinators." It is:

> **Build an agent system that processes shift requests in parallel at machine speed, submits qualified proposals to hospitals within minutes of request receipt, and reserves coordinator attention for cases where judgment is genuinely required — at a scale that supports 10–14x revenue growth without proportional headcount growth.**

The agents are the mechanism of throughput. Coordinators become the exception-handling and quality-oversight layer, not the primary decision-makers on routine cases. This framing must survive Marcus's scepticism: it is the direct answer to "how is this different from the recommendation engine that failed?" The recommendation engine was advisory — coordinators still did all the work, just with a suggestion in front of them. This system changes the default from "human decides, system helps" to "system decides, human reviews exceptions."

---

## 5. Assumptions Log

| Assumption | Confidence | Why needed now | How to validate |
|---|---|---|---|
| 7% mismatch rate has a credential-based component and a preference-based component | High | Required to set separate targets for AR-5 and AR-6 | Analyse historical hospital rejection logs with Kim; classify by rejection type |
| Nurse profile, availability, and credential validity data in the existing database is broadly accurate | Medium | Core dependency — if data is stale, matching quality degrades regardless of agent capability | Validate with Kim and Aaron in Week 1 before build commitment |
| 8 coordinators processing ~960 decisions/day today with average 4.2h fill time implies significant idle/queue time per request | High | Derived from scenario numbers; implies throughput increase is achievable without more nurses in the database | Confirm actual daily request volume and queue size with Kim |
| Same-nurse multi-hospital submission concurrency is a frequent occurrence, not an edge case | Medium | Drives AR-8 concurrency requirement | Confirm volume of concurrent submissions with coordinator team |
| Human-in-the-loop at 85% confidence threshold is acceptable to Marcus | Low | Marcus deferred this decision to FDE; we need a starting point | Present consequences framework to Marcus in Week 1; get explicit threshold decision |

# 02 — Engagement Intake & Scope
## MedFlex Engagement — Gate 3

> Status: Draft v1.0 — 2026-05-12 (Thursday EOD interim)
> Source material: Gate3-Participant-Pack.md, discovery-session-result (Marcus Reyes role-play), discovery-results.md
> Author: Denis Yakovlev

---

## 1. Business Context

**Client:** MedFlex — healthcare staffing agency, 200 employees, 5-state US region. B2B with hospital systems, B2C with travel nurses.

**Business model:** MedFlex acts as an intermediary. Hospitals submit shift requests; MedFlex matches qualified, available travel nurses and submits proposals. Hospitals select from competing agency proposals. MedFlex earns on placed shifts.

**Strategic situation:** Series B just closed. Board wants $200M revenue in 24 months (current: ~$14M). Two prior AI projects failed (chatbot, recommendation engine). Marcus is results-oriented, sceptical of AI-for-AI's-sake, and time-pressured. He will support a solution if it moves the speed and accuracy metrics he cares about.

**Engagement mandate:** Design the agentic transformation of MedFlex's shift matching, compliance validation, and coordination workflow. Deliver an architecture and initial capability build in 8 weeks, with visible ROI onset within that window.

---

## 2. Stakeholder Map

| Role | Name | Availability | What they hold | Design dependency |
|---|---|---|---|---|
| CEO / Primary contact | Marcus Reyes | Available — engaged | Revenue targets, board pressure, strategic priorities, AI risk tolerance | All scope decisions go through Marcus |
| Senior coordinator / Operations lead | Kim | Not yet available — deferred | Undocumented matching heuristics, actual coordinator workflow, real data quality picture | **Critical blocker** — matching agent calibration requires Kim's input in Week 1 |
| IT lead | Aaron | Not yet available — deferred | ServiceNow API access, nurse database schema, integration options | **Critical blocker** — no build starts without confirming API access |
| Compliance lead | Linda | Not yet available — deferred | Credential re-verification schedule, regulatory requirements by state | In-scope only to the extent that credential validity data format is defined |
| 8 coordinators | Named individually by Kim | Not yet available | Tacit matching patterns, daily workflow, change readiness | **Adoption risk** — prior AI failure was partly adoption; coordinators must be engaged early |
| Hospital procurement contacts | External, not available | External | Shift requirements, preference data, feedback on past assignments | Indirectly available through historical rejection logs and quality score data |
| Travel nurses (roster) | External, thousands | External | Availability self-managed; shift preference profiles | Available as database records; not engaged directly in this engagement |

**Key gap:** Three of the four operational SMEs (Kim, Aaron, Linda) were unavailable in discovery. All three are required before build Week 1 ends. Marcus must facilitate access or the 8-week timeline is at risk.

---

## 3. Current State Summary

### 3.1 Systems landscape [DISCOVERY + SCENARIO]

| System | Role | Data format | Integration posture |
|---|---|---|---|
| ServiceNow | Queue management for all inbound shift requests (email / portal / phone all land here) | **Raw free text** — no structured parsing | Primary intake point; API access needed from Aaron; structure is a blocker |
| Nurse database | Profiles, credentials, availability, hospital preferences, quality scores | Structured database (confirmed) | Primary data source for matching; schema unconfirmed without Aaron |
| Hospital request channels | Email (primary), portal, phone | Free text / unstructured | Not changed by this engagement — hospital-facing channels stay as-is |
| Nurse notification | SMS / email, nurse preference-based | Automated, existing mechanism | Confirmed working; agent inherits this channel |
| Compliance database | External regulatory databases; internal credential records | Unknown — likely portal access (Aaron question) | Relevant only as data source for credential validity on nurse profile card |

### 3.2 Coordinator workflow (high level, unvalidated — needs Kim)

1. Pick up shift request from ServiceNow queue (raw free text)
2. Manually parse: shift date/time, required credentials, specialty, hospital-specific preferences
3. Search nurse database: filter by credential match, availability on shift date, proximity
4. Check credential validity on nurse profile card (credential expires before shift date → discard)
5. Rank candidates by hospital preference + nurse preference + quality score
6. Submit proposal to hospital (manually)
7. Send assignment notification to matched nurse (SMS or email)
8. Handle no-show if hospital calls (reactive)

**Steps 1–6 are the primary automation targets.** Step 7 is already partially automated. Step 8 is a gap the no-show risk scoring can partially address.

---

## 4. Constraints

| Constraint | Source | Design impact |
|---|---|---|
| 8-week engagement horizon | Marcus, confirmed | Architecture must deliver visible ROI onset by Week 8; full capability in phases beyond that |
| Hospital-facing submission channels unchanged | Engagement brief + prior chatbot failure | ServiceNow/email/portal remain the intake surface; agent processes what lands, not how it arrives |
| Nurse-facing channels unchanged | Engagement brief | SMS/email notification via existing mechanism; no new nurse app or portal in this engagement |
| Pricing / margin optimisation out of scope | Engagement brief | Agent matches; existing pricing process applies |
| Compliance credential onboarding pipeline out of scope | Marcus (confirmed separate team) | The onboarding pipeline (background checks, initial credentialing) is Linda's team. The agent reads credential status from the profile card — it does not manage the onboarding process. |
| No layoffs — growth absorption model | Marcus, confirmed | Coordinators shift from decision-makers to exception handlers and supervisors; headcount may grow modestly as volume grows, not shrink |
| Two prior AI failures must not be repeated | Marcus, confirmed | Change management and adoption are first-class delivery requirements, not afterthoughts |
| Data quality not validated | Discovery gap | Nurse profiles, availability, and credential data assumed accurate — this assumption must be tested in Week 1 with Kim and Aaron before build commitment |

---

## 5. Risks

| Risk ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | ServiceNow API access or schema is more constrained than assumed — free-text requests cannot be programmatically retrieved or are not machine-readable | High | High — blocks entire intake pipeline | Aaron access in Week 1 is mandatory; fallback: email polling as alternate intake if ServiceNow API is unavailable |
| R2 | Nurse availability data is stale — nurses do not actively update their availability | Medium | High — matching agent will propose nurses who are not actually available; no-show rate may increase initially | Validate data freshness with Kim in Week 1; consider active availability re-ping as Phase 2 feature |
| R3 | Coordinator adoption resistance — staff repeat the recommendation-engine rejection | High | High — without coordinator cooperation, the exception handling layer breaks | Coordinators briefed as supervisors, not targets of replacement; demo in Week 3-4 review mode where they review all proposals before submission; gather explicit feedback |
| R4 | Matching accuracy too low for autonomous submission at Week 5-6 confidence threshold | Medium | Medium — delays autonomous submission, but coordinator-review mode still improves speed significantly | Start in full review mode; calibrate confidence threshold using real decisions from Weeks 3-4; do not commit to autonomous submission until accuracy validated |
| R5 | Credential validity data on nurse profile card is not automatically updated — a lapsed credential is not reflected in the database | Medium | High — hard filter credential gate fails silently; non-compliant nurse proposed to hospital | Validate with Linda: how frequently is the profile card updated? Is there a mechanism for automated invalidation when re-verification deadline passes? |
| R6 | Concurrent multi-hospital submission concurrency logic fails — same nurse confirmed by two hospitals | Medium | High — double-booking creates guaranteed no-show; reputational damage | Concurrency state management (AR-8) must be designed and tested before autonomous submission goes live |
| R7 | Marcus pushes for even faster timeline (6 weeks) under board pressure | Medium | Medium — compresses testing phases; R4 becomes more acute | Present confidence-threshold model as a dial, not a binary; explain that faster autonomous submission requires shorter calibration window and higher initial error rate |

---

## 6. MVP Scope (8-Week Engagement)

### 6.1 In scope

| Capability | Description | Phase |
|---|---|---|
| Shift request intake parsing | Extract structured shift requirements (date/time, credential class, specialty, hospital ID) from free-text ServiceNow queue entries | Week 1–3 |
| Multi-criteria nurse-shift matching | Match nurses against parsed shift requirements using: credential class × credential validity at shift date × availability × proximity × hospital preference × nurse preference × quality score | Week 2–4 |
| Credential validity hard filter | Reject any nurse candidate whose required credential expires before or on the shift date — enforced at machine speed, not manual check | Week 2–4 |
| Confidence-scored candidate ranking | Each proposal includes a confidence score and brief reasoning trace. Proposals above threshold (to be calibrated with coordinators) auto-submit. Below threshold: escalate to coordinator review queue. | Week 4–6 |
| Hospital proposal submission | Automated submission of top-ranked nurse to hospital via existing submission channel | Week 5–6 |
| Concurrent submission state management | Track nurse reservation state across all open submissions. Withdraw nurse from other hospitals when any hospital confirms. | Week 5–6 |
| Nurse assignment notification | Trigger existing SMS/email notification mechanism upon confirmed hospital acceptance | Week 3 (wiring existing system) |
| No-show risk scoring | Score each proposed nurse for no-show risk based on historical no-show record. Flag high-risk proposals to coordinator before submission. | Week 6–8 |
| Coordinator oversight dashboard | Real-time view of: queue state, proposals pending review, confidence scores, escalation flags, confirmed shifts, no-show risk alerts | Week 4–5 |

### 6.2 Out of scope — with rationale

These items are explicitly excluded from the 8-week engagement. Rationale is engagement-specific, not lifted verbatim from the brief.

| Item | Rationale |
|---|---|
| **Hospital-facing submission portal or chatbot** | Prior chatbot failure demonstrated hospitals will not use agency-specific interfaces. Hospitals submit by email/portal/phone today — those channels stay unchanged. Our engagement is an internal processing layer. Adding a new hospital channel is out of scope and contra-indicated by evidence. |
| **Nurse-facing mobile app or portal** | Nurses today use SMS/email. Changing nurse-facing channels requires UX design, adoption, and testing that are beyond the 8-week window. Active confirmation (reply-required) may reduce no-shows but is a Phase 2 feature — see below. |
| **Active nurse confirmation workflow** | Currently nurses receive a notification and silence = accepted. Active confirmation (nurse must reply to confirm) would reduce passive no-shows but requires protocol change, nurse communication redesign, and timeout/escalation logic. Deferred to Phase 2; no-show risk scoring is the Phase 1 mitigation. |
| **Credential onboarding pipeline (background check, initial credentialing)** | Linda's team manages nurse onboarding independently. The credential status they produce lands on the nurse profile card — our agent reads that status as input. We do not manage or automate the onboarding workflow itself. |
| **Compliance re-verification scheduling** | The legal cadence for re-verification is regulated and owned by Linda's team. The agent reads current credential validity; it does not trigger or manage re-verification cycles. |
| **Nurse continuing-education renewal automation** | Out of scope per engagement brief. Phase 3 or beyond. |
| **Pricing / margin optimisation** | The agent matches on qualifications and fit — not price. MedFlex's existing pricing process applies. Introducing pricing optimisation would require integrating financial data and negotiation logic that is a separate engagement. |
| **Quality score model training from scratch** | The existing nurse-hospital quality score is used as an input signal to the matching agent. Improving or retraining the quality model is a Phase 2 task dependent on Phase 1 data collection. |
| **Multi-agency nurse deduplication** | MedFlex cannot control whether a competing agency submits the same nurse. This is an external market fact. Our no-show risk scoring partially accounts for it (nurses with high no-show history are flagged). Full deduplication across agencies is not technically feasible. |
| **Hospital contract / preferred-agency management** | The commercial relationship (being on a hospital's preferred supplier list) is a sales team function. Our system optimises proposals within existing commercial relationships; it does not manage those relationships. |

---

## 7. Engagement Delivery Model

**Marcus's role:** Decision-maker on scope trade-offs, threshold calibration approval (human-in-the-loop confidence thresholds), and change management sponsorship with coordinators.

**FDE team role:** Architecture, specification, build-loop management, integration with Aaron's team.

**Critical dependencies before Week 2 build starts:**
1. Kim availability (1 session minimum) — coordinator workflow walkthrough and data quality assessment
2. Aaron availability — ServiceNow API schema and nurse database schema
3. Historical shift request sample — 50+ real requests from ServiceNow for intake parser testing
4. Historical rejection logs — needed to establish M3/M4 baselines

**Week 1 is discovery-completion week, not build week.** Without Kim and Aaron, build commitment is premature.

# 03 — Agentic Solution Architecture
## MedFlex Engagement — Gate 3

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

