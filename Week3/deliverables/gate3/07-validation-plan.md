# 07 — Validation Plan
# MedFlex Agentic Matching System — Gate 3

> Status: Gate 3 submission — 2026-05-13
> Author: Denis Yakovlev
> Architecture source: 03-architecture.md
> Capability specs: 04a-capability-spec-intake-parser.md, 04b-capability-spec-matching-agent.md
> Risk register: 02-intake-scope.md (§ Risks)

---

## 1. Validation Strategy Overview

**Approach:** Layered validation that mirrors the two-phase autonomy ramp. Each layer builds on the previous; no layer is skipped. Advancement from one layer to the next requires meeting quantitative exit criteria — not elapsed time.

**Principle:** The system handles healthcare staffing. A credential mismatch has patient safety implications. Validation therefore prioritises correctness over speed. Shadow mode is mandatory before any autonomous submission.

**Layers:**

| Layer | Scope | Gate to advance |
|---|---|---|
| Unit | Individual component logic — parse accuracy, ranking logic, filter correctness | All unit tests pass; coverage ≥ 90% on critical paths |
| Integration | End-to-end pipeline: ServiceNow record → parse → filter → match → proposal | Pipeline produces correct output on ≥ 50 historical cases |
| Shadow mode | Agent runs in production alongside coordinators; proposals compared, not submitted | Agreement rate ≥ 90% over 200+ decisions; no credential mismatches |
| Production monitoring | Agent submits autonomously within pilot boundary; continuous monitoring active | Rollback triggers defined and armed; kill-switch operational |

---

## 2. Per-Capability Validation

### 2.1 Intake Parser Agent

#### Accuracy measurement

- **Definition of correct:** A parsed shift record is correct if a coordinator reviewing the same raw text would produce the same values for all required fields (shift_date, shift_start_time, shift_duration_hours, required_credential_classes, specialty, priority_flag) without needing correction.
- **Measurement method:** During Phase 0, every parser output in the pilot cohort is reviewed by a coordinator. Coordinator corrections are logged. Accuracy = (records with zero corrections) / (total records reviewed).
- **Acceptance threshold:** ≥ 90% of pilot cohort records require no coordinator correction on any required field. Parse escalation rate (records with parse_confidence < 0.70) must be < 15% of total volume.
- **Test corpus:** Initial: 50 historical ServiceNow requests (exported by Marcus/delegate, Week 1). Ongoing: live pilot traffic (50–100 requests/day from the pilot slice).

#### Edge case inventory

| # | Edge case | Expected behavior | Test approach |
|---|---|---|---|
| 1 | Ambiguous credential abbreviation ("cardiac cert" without hospital profile context) | Field confidence capped at 0.60; added to unresolved_fields; L1 escalation triggered | Inject test records with ambiguous credentials; verify escalation fires and confidence is below threshold |
| 2 | Implicit reference ("same as last Tuesday") with zero matching prior records | All inherited fields set to null; confidence = 0.20; PARSE_PARTIAL status; L1 escalation | Insert a request referencing non-existent prior record; verify parse_status and escalation payload |
| 3 | Multi-shift single entry (3 dates in one request) | SPLIT_REQUIRED status; 3 shift records emitted with correct multi_shift_parent_id linkage; L1 confirmation escalation | Submit a multi-date request; verify record count, parent linkage, and coordinator confirmation gate |
| 4 | Phone-transcribed request with garbled text | 0.08 flat penalty applied; overall confidence likely below 0.75; phone-specific escalation note attached | Submit PHONE_TRANSCRIBED records with known transcription artifacts; verify penalty and note |
| 5 | Duplicate ServiceNow record (same request_id submitted twice) | Second submission returns existing shift record without LLM re-invocation | Submit same request_id twice; verify idempotency (no second LLM call, same shift_id returned) |
| 6 | Hospital profile unavailable (404 on hospital lookup) | Parse proceeds without context; 0.05 penalty applied to all field confidence scores; reasoning_notes documents degraded mode | Mock hospital API to return 404; verify penalty, notes, and that parse still completes |

#### Failure modes

| Mode | Consequence | Detection signal | Mitigation | Severity |
|---|---|---|---|---|
| LLM API timeout or error | No shift record emitted; request stays unprocessed | HTTP 5xx or timeout logged; retry counter increments | Retry once after 5s; if second attempt fails, L5 escalation to IT (Aaron); parser enters degraded mode | High |
| LLM hallucination (field value not in raw text or context) | Incorrect shift record could reach matching pipeline | Field value not traceable to raw_text, hospital profile, history, or taxonomy | Hallucination detection: post-parse validation checks each field against source data; flag rate > 2%/day triggers prompt review | Critical |
| credential_taxonomy.json missing or malformed | Parser cannot start; all records stall | Startup health check fails; L5 alert fires | Parser refuses to start without valid taxonomy; IT restores file; records queued during outage processed on restart | High |
| ServiceNow API unavailable | No new records ingested | Polling returns 5xx or connection timeout; alert after 3 failed attempts | Exponential backoff (10s, 30s, 60s); alert IT; manual polling instruction to coordinator as fallback | High |
| Stale hospital request history | Implicit references resolve against outdated records; potentially incorrect field inheritance | Coordinator override on implicit-reference records exceeds 20% | Reduce implicit_reference confidence cap; add freshness check on history API response | Medium |

---

### 2.2 Matching Agent

#### Accuracy measurement

- **Definition of correct:** The agent's top-ranked candidate is the same nurse the coordinator would have selected (or the coordinator accepts the agent's top candidate without override). Where the coordinator selects a different nurse, the override reason is logged.
- **Measurement method:** Shadow mode comparison — agent produces ranked list; coordinator independently selects; agreement is measured. Override rate = (coordinator picks a different top candidate) / (total reviewed cases).
- **Acceptance threshold:** Coordinator override rate < 5% on reviewed cases over a minimum of 100 reviewed decisions (Phase 0 → Phase 1 transition criterion from architecture).
- **Baseline comparison:** Shadow mode: agent decision vs. coordinator decision side-by-side. Target agreement rate ≥ 90% on the top-ranked candidate across the pilot cohort.

#### Edge case inventory

| # | Edge case | Expected behavior | Test approach |
|---|---|---|---|
| 1 | Nurse flagged in hospital_preferred_nurses as FLAGGED | Nurse excluded entirely from ranked output; exclusion noted in reasoning trace; not merely ranked lower | Insert FLAGGED nurse into candidate pool; verify absence from output and presence in trace |
| 2 | Top candidate has temporal no-show pattern at this hospital on this day-of-week | Agent ranks a more reliable nurse higher despite lower aggregate quality score; reasoning trace cites the pattern | Construct nurse profile with day-specific late arrivals; verify ranking inversion and trace explanation |
| 3 | Same nurse is top match for two concurrent requests (D3 arbitration) | Agent arbitrates based on hospital tier, relationship risk, and contract value; reasoning trace explains the allocation | Simulate concurrent matching requests; verify arbitration logic and that the less-critical hospital gets next-best |
| 4 | Empty candidate pool after credential filter (zero available nurses) | Matching Agent NOT invoked; MATCH_NO_CANDIDATES escalation sent directly from Credential Validity Filter | Provide an empty filtered pool; verify escalation fires without agent invocation |
| 5 | All candidates have availability_confirmed = false | No candidates ranked; escalation triggered; reasoning trace notes all were unavailable | Provide pool where all nurses are unavailable; verify empty ranking and escalation |
| 6 | Coordinator notes contain explicit negative signal ("OR team doesn't like her pace") | Nurse ranked lower for this hospital despite otherwise strong score; reasoning trace cites the note | Inject coordinator_notes with negative signal; verify ranking demotion |

#### Failure modes

| Mode | Consequence | Detection signal | Mitigation | Severity |
|---|---|---|---|---|
| Nurse database read API unavailable | Cannot retrieve nurse profiles for ranking | HTTP 5xx or timeout on nurse profile API | Retry with backoff; if unavailable for > 60s, escalate to coordinator with pre-filtered list only (no ranking); L5 to IT | High |
| Quality score data stale or missing | Ranking uses global fallback or produces low-confidence results | quality_score_at_hospital is null for > 30% of candidates in a single request | Use quality_score_global as fallback; flag in reasoning trace; lower match confidence by 0.10 | Medium |
| Concurrency state stale (nurse already confirmed elsewhere but state not updated) | Agent proposes a nurse who is no longer available; potential double-booking | Hospital rejection (H1) for "nurse unavailable"; reconciliation finds unreconciled confirmed state | Daily reconciliation scan; Concurrency State Machine event replay; coordinator alerted to manually withdraw | Critical |
| LLM produces ranking that violates hard constraints (ranks a FLAGGED nurse) | Proposal sent to hospital with a nurse they explicitly refused | Post-ranking constraint validation check flags FLAGGED nurse in output | Hard post-filter: any FLAGGED nurse in ranked output is removed before output is finalized; alert if this fires (indicates prompt drift) | Critical |
| Match confidence uniformly low (< 0.5) across all candidates | No strong match exists; submitting weakest-best risks rejection | All candidates below minimum threshold | Escalate to coordinator immediately; do not submit; reasoning trace explains why pool is weak | Medium |

---

## 3. System-Level Concerns

### 3.1 ServiceNow API Rate Limits

- **Current limits:** [ASSUMED — confirm with Aaron, Week 1. Estimated: standard ServiceNow REST API allows 1,000 requests per hour for a single integration user.]
- **Expected request volume:** Polling at 60-second intervals = 60 requests/hour for queue polling. Burst: up to 100 records retrieved in a single poll response during peak (Monday morning queue).
- **Mitigation strategies:**
  - **Request batching:** Retrieve all NEW records in a single paginated API call per poll interval rather than individual record fetches. Maximum page size = 100 records.
  - **Exponential backoff:** On HTTP 429 (rate limited): back off 30s → 60s → 120s. Resume normal polling after successful response.
  - **Local caching:** Cache hospital profile data (changes rarely — refresh every 24 hours or on cache miss). Cache credential_taxonomy.json and unit_taxonomy.json at startup (static config). Cache last 30 days of shift record history per hospital (refresh on new record creation).
- **Monitoring:** Track requests-per-minute against known rate limit. Alert at 80% of limit. Dashboard metric: API call count per component per hour.

### 3.2 Regulatory Drift

- **Risk:** Credential requirements change across the 5-state region. A credential class valid today may be insufficient tomorrow if state regulations update (e.g., new certification requirement for ICU nurses in State X).
- **Detection:**
  - Monthly review of state nursing board bulletins (manual — compliance team responsibility, not automated).
  - credential_taxonomy.json includes a `last_verified_date` per state-credential pair. Entries older than 90 days are flagged for Linda's team to re-verify.
  - Automated alert: if a credential class referenced in a shift record has `last_verified_date` > 90 days, add a soft warning to the coordinator view (not a hard block — but visibility).
- **Update cadence:** credential_taxonomy.json updated by compliance team quarterly at minimum; ad-hoc updates on regulatory bulletin receipt.
- **Mitigation:** Credential Validity Filter operates on the nurse's credential expiry date (hard data), not on regulatory awareness. Regulatory drift affects which credential classes to require (taxonomy), not whether a specific nurse's credential is expired. Taxonomy update is a configuration change — no code deploy required.

### 3.3 Model Accuracy Drift

- **Risk:** LLM behavior changes over time (model updates, prompt sensitivity, distribution shift in request patterns). Parser accuracy or matching quality may degrade without visible code changes.
- **Detection method:**
  - **Weekly accuracy audit:** Sample 20 parsed records from the past 7 days; coordinator reviews for correctness. Track accuracy trend over time.
  - **Coordinator override rate tracking:** Rolling 7-day override rate. If rate increases by > 5 percentage points from calibrated baseline, alert fires.
  - **Parse escalation rate tracking:** Rolling 7-day escalation rate. Sustained increase (> 3 percentage points above Phase 0 calibrated baseline for 5 consecutive days) triggers review.
  - **Hospital callback rate tracking:** H1 (rejection) rate per week. Increase > 2 percentage points above baseline triggers matching quality review.
- **Alert thresholds:**
  - Parser accuracy drops below 85% on weekly audit → prompt engineering review within 48 hours
  - Coordinator override rate exceeds 10% (rolling 7-day) → immediate Phase 1 pause; revert to Phase 0 until root cause identified
  - Hospital callback (H1) rate exceeds 5% (rolling 7-day) → auto-submit paused; manual review resumes
- **Retraining/recalibration trigger:** Not "retraining" (MedFlex does not fine-tune) — recalibration means: prompt revision, confidence threshold adjustment, or taxonomy update. Triggered when any alert threshold is breached and sustained for > 3 days.
- **Monitoring dashboard:** Accuracy metrics dashboard (weekly audit results, override rate, escalation rate, callback rate) visible to operations lead (Kim) and FDE team. Updated daily.

### 3.4 Single Points of Failure

| SPOF | Impact if down | Redundancy/Degradation strategy |
|---|---|---|
| ServiceNow API | No new requests ingested; entire pipeline stalls | Polling fallback with backoff; coordinator manual queue check; records auto-requeue on ServiceNow reconnection |
| Nurse database API | Matching Agent cannot retrieve profiles; no ranking possible | Escalate all cases to coordinator manual workflow; maintain last-known nurse availability cache (stale within 24h) for emergency triage |
| LLM API (parser) | No parsing; requests accumulate unprocessed | Retry with backoff; if down > 5 minutes, alert IT + route raw ServiceNow records directly to coordinator queue for manual parsing (existing workflow, degraded speed) |
| LLM API (matching) | No ranking; parsed records accumulate | Retry with backoff; if down > 5 minutes, coordinator receives parsed shift record + full filtered candidate list without ranking; coordinator ranks manually |
| Concurrency State Machine | Reservation state not tracked; risk of double-booking | Kill-switch: pause all auto-submissions immediately; coordinator must manually confirm reservation state before any proposal is sent; daily reconciliation catches any drift |
| Credential Validity Filter | No candidate pool filtering; matching cannot proceed safely | Hard stop: matching does not proceed without credential filter. If filter service is down, all cases escalate to coordinator; no bypass path exists (patient safety constraint) |

---

## 4. Compliance Risk

### 4.1 Credential validation correctness

- **Patient safety implication:** If the Credential Validity Filter passes a nurse whose credential has actually expired, MedFlex proposes an unqualified nurse to a hospital. If placed, this nurse works without valid credentials — a regulatory violation with potential patient safety consequences and MedFlex liability exposure.
- **Testing approach:**
  - **Unit tests:** 100% path coverage on credential date comparison logic. Test cases include: credential expires day-of-shift (fail), credential expires day-after-shift (pass), credential with no expiry date (fail — treated as unknown/expired), multiple credentials where one is valid and one is expired (fail — all required credentials must be valid).
  - **Integration test:** End-to-end: submit a shift record requiring [RN, ACLS]. Nurse pool includes nurses with: (a) both valid, (b) RN valid but ACLS expired, (c) both expired. Verify only (a) appears in filtered output.
  - **Regression suite:** Every credential mismatch incident (H3 class callback where root cause is credential) is added as a permanent regression test case.
  - **Phase 0 validation:** During Phase 0, every credential match is verified by coordinator as part of the review workflow. Any false pass (credential filter says valid, coordinator identifies it as expired) is a P0 incident — immediate investigation and regression test.
- **Audit trail:** Every credential check is logged: `{nurse_id, credential_class, expiry_date, shift_date, result: PASS|FAIL, checked_at}`. Logs retained for 7 years (healthcare compliance standard). Queryable for compliance audits.

### 4.2 Matching decision accountability

- **Reasoning trace requirements:** Every Matching Agent output includes a per-candidate `reasoning_trace` (string, max 2000 chars) explaining why this nurse was ranked at this position. Traces are human-readable and reference specific data points (quality score, proximity, preference signal, no-show history). Traces are immutable once written — no post-hoc editing.
- **Human override path:** In Phase 0, coordinator can override any agent recommendation. Override is logged with reason. In Phase 1, coordinator can halt any auto-submission within the SLA window (15 minutes). Kill-switch pauses all auto-submissions instantly.
- **Audit retention:** All matching decisions (ranked lists, reasoning traces, coordinator overrides, final submissions) retained for 3 years minimum. Hospital callback records (H1–H4) cross-referenced to the matching decision that produced them.

---

## 5. Testing Strategy

| Layer | Scope | Tools | Frequency | Owner |
|---|---|---|---|---|
| Unit | Individual functions: parse logic, confidence scoring, credential date comparison, ranking dimension calculations | pytest (Python); mocked external APIs; synthetic test data | Every code change (CI); pre-merge gate | FDE team |
| Integration | End-to-end pipeline: ServiceNow record → parser → credential filter → matching agent → proposal output | pytest + integration test harness; real API contracts (staging); 50+ historical request corpus | Daily in CI; weekly with refreshed test data | FDE team + Aaron (staging access) |
| Shadow mode | Full production pipeline running alongside coordinators; agent produces proposals that are compared to coordinator decisions but NOT submitted to hospitals | Production environment; shadow pipeline; coordinator comparison dashboard | Continuous during Phase 0 (Weeks 3–5); minimum 200 reviewed decisions before Phase 1 transition | Kim (coordinator review) + FDE team (analysis) |
| Production monitoring | Agent submits autonomously within pilot boundary; all metrics tracked in real-time; rollback triggers armed | Production monitoring stack; alerting; kill-switch; daily reconciliation | Continuous from Phase 1 onward | Operations (Kim) + FDE team + IT (Aaron) |

### Shadow mode design

- **Duration:** Minimum 3 weeks (Weeks 3–5) or until 200+ decisions reviewed — whichever is longer. Shadow mode does not end on a date; it ends when exit criteria are met.
- **Comparison:** For each shift request in the pilot cohort, both the agent and the coordinator independently produce a decision. Agent's ranked list is logged but not shown to the coordinator during their decision. Post-decision, outcomes are compared.
- **Agreement rate threshold to advance:** ≥ 90% agreement on top-ranked candidate across 200+ decisions. "Agreement" = coordinator's selected nurse matches agent's #1 or #2 ranked candidate.
- **Disagreement analysis process:** Every disagreement is categorised:
  - Agent correct, coordinator had additional context → note for future data enrichment
  - Coordinator correct, agent missed a signal → prompt engineering / data gap investigation
  - Legitimate difference of judgment → document for threshold calibration (ambiguous cases)
  - Agent critical error (wrong credential, FLAGGED nurse ranked) → P0 incident; shadow mode extended until root cause resolved

---

## 6. Rollback Plan

| Trigger | Detection | Rollback action | Recovery time |
|---|---|---|---|
| Coordinator override rate > 10% (rolling 7-day) | Automated alert from monitoring dashboard | Pause Phase 1 auto-submit; revert to Phase 0 (full coordinator review) for all pilot cases | Immediate (< 5 minutes to disable auto-submit) |
| Hospital callback (H1) rate > 5% (rolling 7-day) | Automated alert; H1 incident count tracked daily | Pause auto-submit; all proposals require coordinator confirmation; root cause investigation | Immediate pause; investigation 24–48 hours |
| Credential mismatch incident (any single H3 with credential root cause) | Hospital reports credential issue; coordinator confirms false pass | Kill-switch: all auto-submissions halted immediately; credential filter audit; no auto-submit until fix confirmed | Immediate kill; filter audit 4–8 hours; resume after IT + compliance sign-off |
| LLM API degradation (error rate > 5% over 15 minutes) | API health monitoring; error rate threshold alert | Parser enters degraded mode; all new requests routed to coordinator queue for manual processing | Automatic fallback; resume when API health restored (checked every 60s) |
| Concurrency state inconsistency (reconciliation finds unmatched confirmed state) | Daily reconciliation scan; or coordinator reports double-booking | Pause auto-submit; manual reconciliation of all open reservations; coordinator confirms each in-flight proposal | Immediate pause; reconciliation 2–4 hours depending on open reservation count |
| Parse accuracy below 85% on weekly audit | Weekly audit results; accuracy tracking dashboard | Prompt engineering review triggered; if unfixed after 48h, parse confidence threshold raised to 0.80 (more escalations, fewer errors) | Review within 48 hours; threshold adjustment is a config change (minutes) |

### Kill-switch specification

The kill-switch is a single operational control that immediately halts all autonomous submissions system-wide. It does not require a code deploy or system restart.

- **Activation:** Operations lead (Kim), IT (Aaron), or FDE team can activate via dashboard toggle or API call.
- **Effect:** All proposals in the pipeline switch to "coordinator confirmation required" regardless of confidence score. No proposal leaves MedFlex without human approval.
- **Scope:** Affects the entire pilot slice (not per-hospital — a credential issue at one hospital may indicate a systemic filter defect).
- **Deactivation:** Requires sign-off from both Operations (Kim) and IT (Aaron) confirming root cause resolved and regression test added.

---

## 7. Validation Timeline

| Week | Activity | Success criteria |
|---|---|---|
| 1–2 | Unit + integration testing against historical corpus; parser accuracy baseline; API integration validation with Aaron | All unit tests pass; integration pipeline produces correct output on ≥ 50 historical cases; ServiceNow API schema confirmed |
| 3–4 | Shadow mode begins on pilot slice; coordinator comparison; matching quality baseline established | Shadow mode running; first 100 coordinator-reviewed decisions logged; no credential mismatches; parse escalation rate < 15% |
| 5 | Shadow mode continues; 200-decision threshold approached; confidence threshold calibration with Kim; disagreement analysis | Agreement rate ≥ 90% over 200+ decisions; threshold value proposed to Marcus; all P0 disagreements resolved |
| 6 | Phase 1 transition (if exit criteria met); pilot auto-submit enabled; kill-switch armed; board metrics prepared | Auto-submit active on pilot slice; all rollback triggers armed and tested; board-presentable metrics: time-to-proposal, override rate, callback rate |
| 7–8 | Pilot expansion; production monitoring; model drift monitoring established; weekly audit cadence confirmed | Expanded pilot volume running; no rollback triggered; weekly audit process operational; drift monitoring producing alerts correctly |

---

## 8. Phase 0 → Phase 1 Exit Criteria (Cross-Reference)

These criteria are defined in D3 (architecture) Section 1 and validated here:

| Criterion | Threshold | Measurement |
|---|---|---|
| Coordinator override rate | < 5% on reviewed cases | Rolling calculation over minimum 100 reviewed decisions |
| Hospital callback rate (H1) on shadow proposals | < 3% | Tracked against proposals that would have been auto-submitted |
| Parse escalation rate | < 15% of total intake volume | Daily count: PARSE_PARTIAL + PARSE_FAILED / total records |
| Marcus formal sign-off | Explicit approval documented | Sign-off meeting with calibrated threshold presented + consequences framework |

All four must be met simultaneously. If any single criterion is not met, Phase 0 continues regardless of calendar week.
