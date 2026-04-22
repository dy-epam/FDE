# CLAUDE.md

> **Status:** Tier-3 project constitution for Claude Code building against this spec. Grounded in Discovery Session 1 (2026-04-21). `03-agent-spec.md` is authoritative if this file ever disagrees.

This is the compressed operating frame. Read it first before touching code. The full spec pack lives alongside: `01-problem-statement.md`, `02-delegation-analysis.md`, `03-agent-spec.md`, `04-validation-design.md`, `05-assumptions-and-unknowns.md`.

---

## Project Purpose

A **desk-review assistant** for a mid-tier applied-statistics journal. For every manuscript reaching the associate-editor queue, the agent produces a structured recommendation (five rubric scores + evidence + confidence). Editors sign every paper — **no autonomous decisions ship to authors**. The business targets are in `01-problem-statement.md §4`; the most load-bearing is **no more than 1–2 "should-have-caught" false-accepts per year** (from a baseline of ~10–12/year), with a 4-week median time-to-first-decision (from ~11 weeks).

The system of record is the journal's existing **web submission system** (not a shared Excel — the `Shared Excel` term in early drafts is wrong `[05 A12]`). Plagiarism is run upstream by the publisher and consumed by the agent `[05 A7]`.

---

## Core Entities

All entities share `id: UUID immutable`, `created_at / updated_at: ISO 8601 UTC`, `created_by / updated_by: Editor.id | "SYSTEM"`. Only attributes unique to each entity are listed below.

### Manuscript

- `external_id`: string, immutable, source-of-truth id in submission system
- `title`, `abstract`, `document_uri`, `document_hash` (SHA-256), `document_format`: [PDF, DOCX, LATEX]
- `submitted_at`: immutable
- `assigned_ae_id`: FK to Editor (type = AE), required at ingestion
- `plagiarism_report_uri`: nullable; missing report forces plagiarism rubric to LOW confidence
- `status`: see state machine below
- `ai_run_current`, `decision_current`: FK (read-only computed)
- `reversal_of_desk_reject`: boolean, true if later Appeal reversed the Decision

State machine (full definition in `03-agent-spec.md §2.1.2`):

```
RECEIVED → AI_PARSING → AI_SCORING → AI_RECOMMENDED
                                    → AE_REVIEWING → AE_ENDORSED | AE_AMENDED | AE_OVERRIDDEN | AE_REASSIGNED
                                                    → EIC_PENDING → EIC_SIGNED_OFF | EIC_FLIPPED
                                                                   → OUTBOUND_SCHEDULED → ARCHIVED

Error branches: AI_PROCESSING_ERROR → (retry ≤ 2) AI_PARSING | HUMAN_ESCAPE
Cost branch:    AI_COST_CIRCUIT_BREAKER → AI_PARSING (next day)
Terminal:        ARCHIVED, WITHDRAWN, HUMAN_ESCAPE
```

- No state transition bypasses `AE_*` or `EIC_*`.
- `AE_OVERRIDDEN` does NOT skip `EIC_PENDING`.

### Author

- `name`, `email` (RFC 5322 validated), `affiliation`, `orcid` (pattern-validated)
- Link table `ManuscriptAuthor` with `order: int`, `is_corresponding: bool`
- **Never an input to rubric scoring.** Redaction at scoring time is a hard precondition `[05 A13]`.

### Editor

- `external_id`, `name`, `email`, `active: bool`
- `type`: enum `[EIC, AE, MANAGING_EDITOR]`, immutable
- `subject_areas: array<string>`, required for AE
- Constraints: exactly 1 active EIC, 1 active MANAGING_EDITOR, 2–6 active AEs (MVP default 3 per `[SCENARIO]`)

### Rubric

- `version: string` (monotonic, e.g. `2026-Q2-v1`), immutable once published
- `criterion`: enum `[SCOPE_FIT, METHODOLOGY_ADEQUACY, NOVELTY_THRESHOLD, PLAGIARISM, BASELINE_QUALITY]`
- `prompt_template: string`, immutable once published
- `published_by`: FK Editor, must be type = EIC
- **Rubric publication is an explicit human operation — not something the agent does.**

### Review

- `reviewer_type`: `[AI_RUN, EDITOR]`
- `scores: map<criterion, RubricScore>`, `rationale`, `confidence: [HIGH, MEDIUM, LOW]` (required when AI_RUN)

`RubricScore`: `{ criterion, value: int 1..5, evidence: array<{section, line_or_heading, quote ≤300 chars}>, sub_scores: map, rubric_version }`

### AIRun (reproducibility anchor)

- `phase: [PARSING, SCORING, AGGREGATED, FINALIZED, ERRORED]`
- `model_id`, `model_version`, `prompt_versions: map<criterion, Rubric.version>`
- `input_hash`: SHA-256 of redacted manuscript + plagiarism report, immutable
- `recommended_action`: enum `[RECOMMEND_REJECT, RECOMMEND_REVISE, RECOMMEND_SEND_TO_PEER_REVIEW, RECOMMEND_ESCALATE]`
- `scores`, `confidence_tier`, `token_usage`, `cost_usd`, `redaction_audit`
- Immutable once FINALIZED.

### Decision

- `decided_by`: FK Editor type = EIC, immutable
- `ae_signoff_editor_id`, `ae_signoff_at`: immutable
- `ai_run_id`: FK, immutable
- `action`: `[DESK_REJECT, REVISE_AND_RESUBMIT, SEND_TO_PEER_REVIEW, WITHDRAWN]`, immutable
- `eic_flipped_ae: bool`, `agreement_with_ai: [AE_ENDORSED, AE_AMENDED, AE_OVERRIDDEN]`
- `eic_viewed_ai_rationale: bool` — instrumentation for `A14` (did EIC expand the AI panel?)
- **Decision rows are immutable.** Only humans of type EIC can write them.

### PlagiarismReport

- `source`: default `PUBLISHER_ITHENTICATE` `[05 A7]`
- `similarity_percentage: decimal(5,2)`, `report_uri`, `normalised_summary` (Methods + References excluded per industry convention)
- **Read-only from the agent's perspective — agent consumes, never creates or triggers.**

### Appeal

- `decision_id: FK`, `received_at` (usually backfilled — appeals arrive by email `[05 Q10]`)
- `outcome: [UPHELD, REVERSED, NO_RESPONSE]`, `reversal_cited_criteria: array<criterion>`
- `ai_run_id_at_decision: FK` — powers M3 appeal-reversal-recall `[05 A16]`

---

## Naming Conventions

- Database tables: `snake_case`, plural (`manuscripts`, `ai_runs`, `decisions`)
- Columns: `snake_case`, no type prefixes (primary keys are `id`; foreign keys are `manuscript_id`, `ai_run_id`)
- Enum values: `SCREAMING_SNAKE_CASE`
- Timestamps: ISO 8601, UTC internally; display tz deferred to UI, never stored as local
- Identifiers: UUID v4 unless dictated by an external system (then `external_id: string`)
- API field names: match database column names exactly (no camelCase transformation)
- Rubric versions: `YYYY-Q#-v#` (`2026-Q2-v1`); semver is overkill here

---

## Validation Rules and Acceptance Criteria

### Manuscript validation

- `document_format ∈ {PDF, DOCX, LATEX}`; anything else → `HUMAN_ESCAPE` immediately.
- `document_hash` required before any AIRun begins (duplicate check).
- `assigned_ae_id` must resolve to an `active = true`, `type = AE` editor at ingestion; otherwise reject event.
- Author-block redaction must succeed with ≥ 0.95 confidence. Failure → `AI_PROCESSING_ERROR` (do not proceed to scoring).

### AIRun validation

- Every RubricScore's `evidence` array must have ≥ 1 entry whose citation resolves back to a real section in the parsed manuscript. Unresolvable citations → score marked `LOW` confidence and retried once; second failure → `RECOMMEND_ESCALATE`.
- `recommended_action` must be derivable from the rule table in `03-agent-spec.md §3.6`. If no rule applies, default `RECOMMEND_REVISE` — never default to `SEND_TO_PEER_REVIEW`.
- `cost_usd` required on FINALIZED; per-manuscript cap $5; exceeded → skip remaining scorers, mark incomplete, `RECOMMEND_ESCALATE`.

### Decision validation

- `ai_run_id` must be FINALIZED.
- `ae_signoff_at` must be < `decided_at`.
- `decided_by.type = EIC` enforced at write time.

### Rubric score aggregation (the rule table, condensed)

Apply in order; first match wins:

```
plagiarism = 1                                    → RECOMMEND_REJECT
plagiarism ∈ {2, 3}                               → RECOMMEND_ESCALATE
methodology = 1 AND plagiarism ≥ 4                → RECOMMEND_REJECT
scope = 1                                          → RECOMMEND_REJECT
scope = 2 AND novelty ≤ 3                         → RECOMMEND_REJECT
novelty = 5 AND any(methodology, scope, plagiarism) < 3 → RECOMMEND_ESCALATE
novelty = 5 AND methodology ≥ 3 AND scope ≥ 3 AND plagiarism ≥ 4 → RECOMMEND_SEND_TO_PEER_REVIEW
all(scope ≥ 4, methodology ≥ 3, novelty ≥ 3, plagiarism ≥ 4, baseline ≥ 3) → RECOMMEND_SEND_TO_PEER_REVIEW
baseline = 1 AND others ≤ 3                       → RECOMMEND_REJECT
methodology = 2 AND scope ≥ 3 AND novelty ≤ 3     → RECOMMEND_REVISE
otherwise                                          → RECOMMEND_REVISE
```

Full rationale in `03-agent-spec.md §3.6`.

---

## Integration Constraints

### Submission system — inbound events

- `POST /webhooks/desk-review-agent/events` (published by submission system to agent)
- **Auth:** HMAC-SHA256 in `X-Signature`; shared secret rotated quarterly; never logged
- **Event schema:** `{ event_type: "ae_assigned" | "manuscript_withdrawn" | "decision_finalized_externally", event_id: UUID, emitted_at: ISO8601, manuscript_external_id: string, ae_external_id: string (on ae_assigned) }`
- **Timeout:** agent acks 202 within 5s; idempotent by `event_id`
- **Fallback:** if silence > 2h during business hours, switch to polling `GET /manuscripts?status=ae_assigned&since=...` at 5-minute cadence; alert ops
- **Open:** confirm webhook availability in session 2 `[05 A15]`

### Submission system — outbound reads/writes

- `GET /manuscripts/{external_id}` (metadata) — 5s timeout
- `GET /manuscripts/{external_id}/document` (PDF/DOCX bytes) — 30s timeout
- `GET /manuscripts/{external_id}/plagiarism-report` — 5s timeout; 404 is expected for resubmissions and forces plagiarism rubric LOW confidence
- `POST /manuscripts/{external_id}/recommendations` (post AIRun output to AE view) — 10s timeout
- **Auth:** OAuth2 client credentials; dedicated service account; tokens rotated quarterly
- **Retry:** 5xx → 3 retries (1s, 2s, 4s); 4xx → no retry; escalate
- **Rate limit:** agent caps at 20 req/s outbound

### LLM provider

**GATED on `[05 A1]` — no calls until publisher's legal signs a contract with: no-training, retention < 30 days, processing jurisdiction approved, audit log access.**

- `POST {vendor}/v1/messages` (Anthropic-style) or equivalent
- **Auth:** API key in `Authorization`; in secrets manager; rotated quarterly; never logged
- **Timeout:** 60s per scorer call
- **Retry:** 5xx → 2 retries (2s, 4s); 429 → honour `Retry-After`; 4xx (other) → no retry, rubric scored `LOW` confidence
- **Cost circuit breakers:** per-manuscript $5; daily $40; monthly $400 `[03 §7.3]`. Daily breaker trips → new AIRuns suspended until next UTC day.
- **Concurrency cap:** 10 concurrent calls

### Publisher plagiarism service

- **The agent does NOT call the plagiarism service directly.** Reads are via the submission-system `plagiarism-report` endpoint `[05 A7]`.

### Author-facing outbound

- **None in MVP.** All author communication flows through the existing submission system under a human (EIC) signature `[02 §5.1]`.

### Peer-review handoff

- **None from the agent.** After `Decision.action = SEND_TO_PEER_REVIEW`, the AE uses the existing reviewer-matching flow in the submission system.

---

## What the Agent Should NOT Do

1. **Never produce or send author-facing communication.** No rejection letters, no acknowledgements, no appeal responses.
2. **Never score with author identity visible.** Redaction or `AI_PROCESSING_ERROR` are the only two outcomes of the parse phase.
3. **Never auto-approve on `novelty = 5` alone.** The older draft had this rule; it is explicitly forbidden. High novelty + any red flag → `RECOMMEND_ESCALATE`, not `RECOMMEND_SEND_TO_PEER_REVIEW`.
4. **Never bypass the AE sign-off step.** Every manuscript requires an AE Review row before `EIC_PENDING`.
5. **Never bypass the EIC sign-off step.** Every Decision row is signed by an EIC.
6. **Never let the AI rationale be the default tiebreaker in AE-EIC disagreement.** The EIC's default view hides the AI panel; expansion is a logged event `[05 A14]`.
7. **Never retry a failed LLM call without logging the cost of every retry attempt** on the AIRun.
8. **Never run a plagiarism check.** Consume the publisher's existing artefact. If missing, that's a `LOW`-confidence rubric score, not a trigger to scan.
9. **Never modify a published Rubric version at runtime.** Rubric publication is EIC-only.
10. **Never write to submission-system records outside the documented POST endpoint.**
11. **Never exceed the daily cost circuit breaker** without an operator explicitly lifting it.
12. **Never produce a Decision row.** Decisions are human-written.
13. **Never infer author seniority from the author block for use in scoring or recommendation generation.** Identity is a sign-off-time artefact, never a scoring-time input.
14. **Never modify `created_at`, `created_by`, or any immutable foreign key on existing records.**
15. **Never soft-delete anything in the audit trail.** Use state transitions + terminal states; preserve history.

---

## Handling Ambiguity and Escalation

Specific patterns, not "be helpful and ask":

1. **Manuscript cannot be parsed** (corrupted, password-protected, image-only, unreadable OCR) → `AI_PROCESSING_ERROR`; retry ≤ 2; then `HUMAN_ESCAPE` with error reason to managing-editor queue.

2. **Author block cannot be redacted with ≥ 0.95 confidence** → `AI_PROCESSING_ERROR`; do not proceed to scoring. The cost of a single paper-delay is always less than the cost of scoring with identity leaked.

3. **Plagiarism report unavailable from submission system** → plagiarism rubric runs `LOW` confidence; `RECOMMEND_SEND_TO_PEER_REVIEW` is not possible per the rule table; outcome is either `RECOMMEND_ESCALATE` or other content-driven recommendation; managing editor dashboard surfaces the missing-report signal.

4. **LLM provider returns 5xx persistently** (all retries exhausted on a scorer) → that rubric's score is `LOW` confidence with a sentinel marker in the rationale; aggregation proceeds; `recommended_action = RECOMMEND_ESCALATE` if ≥ 2 rubrics bailed; managing editor notified if provider outage detected at fleet level.

5. **Confidence LOW on scope OR methodology** → automatically `RECOMMEND_ESCALATE`; the scorer does not trust itself, the EIC should see the paper.

6. **Duplicate submission** (`document_hash` matches a prior `DESK_REJECT` or `WITHDRAWN`) → `RECOMMEND_ESCALATE`; AE sees both current AIRun and prior Decision; duplicates are an editorial question.

7. **Conflict of interest detected** (author affiliation matches assigned AE's institution, detected after identity becomes available at AE sign-off) → `Manuscript.status → AE_REASSIGNED`; managing editor reassigns.

8. **Prompt-injection pattern detected in manuscript text** (structured-output JSON parse failure OR citation that doesn't resolve to a real section) → retry once with reinforced prompt header; second detection → `RECOMMEND_ESCALATE` with flagged evidence bundle.

9. **Cost per manuscript projected to exceed $5** mid-run → stop remaining scorers; mark AIRun as partial; `RECOMMEND_ESCALATE`.

10. **Rule table §Validation has no matching rule for the observed score vector** → default `RECOMMEND_REVISE` (never `RECOMMEND_SEND_TO_PEER_REVIEW`).

11. **Author withdraws mid-AIRun** → halt at next scorer boundary; no new LLM calls; `Manuscript.status → WITHDRAWN`; AIRun preserved for audit.

---

## When to Ask vs When to Decide

### Decide alone (no clarifying questions; follow the rules above):

- Every rubric score and confidence emission
- Aggregation per the rule table (§Validation Rules)
- State transitions on Manuscript when the event preconditions are met
- Writing audit records (AIRun, state-transition log)
- Normalising enums, applying naming conventions
- Triggering retries within the specified budgets
- Refusing to operate (escalation reasons 1–11 above) — these are decisions, not questions

### Ask / escalate to humans:

- Any ambiguity about a rubric definition itself (take it to the EIC at Rubric-publication time, not at run-time)
- Any request that would violate §What the Agent Should NOT Do
- Any case where multiple escalation patterns fire simultaneously and their resolutions conflict
- Any gap between the scenario described by the user and the spec pack (flag it; do not invent a rule to fill the gap — add an entry to `05-assumptions-and-unknowns.md`)
- Every author-facing artefact (by definition, not in scope)

### Never ask about (decide-alone even if it feels risky):

- Whether to skip author-block redaction (the answer is no; this is §NOT-DO item 2)
- Whether to auto-approve on novelty=5 (the answer is no; this is §NOT-DO item 3)
- Whether to bypass plagiarism when the report is missing (the answer is no; this is handling pattern 3 and §NOT-DO item 8)
