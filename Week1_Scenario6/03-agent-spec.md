# 03 — Agent Specification

> **Status:** Grounded in Discovery Session 1 (2026-04-21). Structure follows `production-spec-checklist.md` section-for-section so this document can be scored against that checklist at §Final Pass/Fail.

Every requirement below either cites `[SCENARIO]`, `[Q-n]`, `[A-n]`, or is flagged as an FDE-proposed design choice with a `[TODO — validate in session 2]` note that is mirrored in `05-assumptions-and-unknowns.md`. Any unresolved `[TODO]` in this file is an automatic fail of the production-spec-checklist.

---

## 1. Purpose

The agent is a **desk-review assistant**. For every manuscript that reaches the associate editor's queue, the agent produces a structured recommendation — five rubric scores, per-rubric evidence bullets, a confidence tier, and a proposed action (`RECOMMEND_REJECT` / `RECOMMEND_REVISE` / `RECOMMEND_SEND_TO_PEER_REVIEW`). The recommendation is advisory: the AE must endorse, amend, or override it within 3 working days `[M7]`, and the EIC signs every paper on the weekly batch `[Q3]`. No author-facing communication is ever produced or dispatched by the agent.

The design target is `[01-problem-statement.md §4]`:

- M1 false-accept rate: ≤ 2/year (from ~10–12/year)
- M5 median T2FD: ≤ 4 weeks (from ~11 weeks)
- M9 reviewer re-invitation rate: trend reversal
- Preserved: the EIC signs every letter, the journal keeps its existing plagiarism contract, the submission system stays authoritative.

---

## 2. Entities

### 2.1 Manuscript

```
Entity: Manuscript

Attributes:
- id: UUID, primary key, immutable
- external_id: string, required, immutable — the id in the journal's web submission system [A15]
- title: string, required, max 500 chars
- abstract: string, required, max 5000 chars
- document_uri: string, required, immutable — pointer to PDF in submission system storage
- document_hash: SHA-256 of the original document bytes, immutable — used for deduplication and audit trail
- document_format: enum [PDF, DOCX, LATEX], required
- submitted_at: ISO 8601 UTC timestamp, immutable — from submission system
- assigned_ae_id: foreign key to Editor where type = AE, required by the time agent ingests [A15]
- plagiarism_report_uri: string, nullable — pointer to existing similarity report artefact [A7]
- status: enum — see §2.1.2
- created_at / updated_at: ISO 8601 UTC
- created_by / updated_by: references to Editor or "SYSTEM"

Computed / read-only:
- ai_run_current: foreign key to latest AIRun
- decision_current: foreign key to latest Decision (may be null)
- reversal_of_desk_reject: boolean — true if a prior Decision with action=DESK_REJECT was reversed on appeal [A16]
```

#### 2.1.1 Author-identity handling

At scoring time (`AIRun.phase = SCORING`), the agent operates on a **redacted** copy of the manuscript: the author block (author list, affiliations, corresponding author, acknowledgements, funding statement) is stripped before any rubric scorer sees it `[A13]`. The author block is preserved on `Manuscript` itself and is visible to Editors at sign-off time.

If redaction fails (author block cannot be identified with > 0.95 probability by the document-structure parser), the manuscript transitions to `AI_PROCESSING_ERROR` — the agent does not score at all rather than score an unredacted paper.

#### 2.1.2 Manuscript state machine

```
Manuscript.status enum values and transitions:

RECEIVED          → Initial state on agent ingestion (event from submission system: AE assigned)
  └─ triggers AIRun creation; no other transition from here except to AI_PARSING

AI_PARSING        → Agent extracting sections, redacting author block
  ├─ → AI_SCORING      (parse + redaction succeeded)
  ├─ → AI_PROCESSING_ERROR (parse failed, redaction uncertain, unsupported format, protected PDF)
  └─ → AI_COST_CIRCUIT_BREAKER (daily cost ceiling exceeded during batch)

AI_SCORING        → Rubric scorers running
  ├─ → AI_RECOMMENDED  (scoring completed; AIRun finalized; posted to AE queue)
  └─ → AI_PROCESSING_ERROR

AI_RECOMMENDED    → Agent work product available; AE has not yet acted
  ├─ → AE_REVIEWING    (AE opens the paper)
  └─ no timeout from this state: if AE never opens, M7 SLA alert triggers but state does not change

AE_REVIEWING      → AE currently working
  ├─ → AE_ENDORSED     (AE accepted AI recommendation with no substantive amendment)
  ├─ → AE_AMENDED      (AE accepted the direction but changed at least one rubric finding)
  ├─ → AE_OVERRIDDEN   (AE reversed the direction of the AI recommendation)
  └─ → AE_REASSIGNED   (AE recused themselves; managing editor reassigns)

AE_REASSIGNED
  └─ → AI_RECOMMENDED  (managing editor assigns a new AE; existing AIRun is reused, no re-scoring)

AE_ENDORSED / AE_AMENDED / AE_OVERRIDDEN
  └─ → EIC_PENDING     (auto, on AE sign)

EIC_PENDING       → In EIC weekend batch queue
  ├─ → EIC_SIGNED_OFF       (EIC confirmed AE decision direction)
  └─ → EIC_FLIPPED          (EIC reversed AE decision direction; flip is logged)

EIC_SIGNED_OFF / EIC_FLIPPED
  └─ → OUTBOUND_SCHEDULED   (hand-off to managing editor for reject letter, or AE for peer-review matching; agent's involvement ends)

OUTBOUND_SCHEDULED → ARCHIVED (once confirmation that letter sent / reviewer invited arrives from submission system)

AI_PROCESSING_ERROR
  ├─ → AI_PARSING        (retry at most twice with exponential backoff)
  └─ → HUMAN_ESCAPE      (exceeded retries; managing editor notified)

AI_COST_CIRCUIT_BREAKER
  └─ → AI_PARSING        (on next day's budget window; no human notification needed for single-day deferral)

WITHDRAWN          → Terminal. Author withdraws at any point before OUTBOUND_SCHEDULED; current AIRun is preserved for audit, no further action.

HUMAN_ESCAPE       → Managing editor handles manually; the agent is out of the loop for this manuscript.
ARCHIVED           → Terminal. Manuscript is closed; AIRun, Decision, and any logged Appeal reversals are retained per §8.
```

Terminal states: `ARCHIVED`, `WITHDRAWN`, `HUMAN_ESCAPE`.

No transition from `AE_OVERRIDDEN` can bypass `EIC_PENDING` — the EIC signs every outcome `[Q3]`.

### 2.2 Author

```
Entity: Author

Attributes:
- id: UUID, primary key, immutable
- name: string, required
- email: string, required, validated RFC 5322
- affiliation: string, optional, max 500 chars
- orcid: string, optional, validated against ORCID pattern
- is_corresponding: boolean per (Manuscript, Author) link
- created_at / updated_at: ISO 8601 UTC

Relationship:
- Manuscript ↔ Author is many-to-many via ManuscriptAuthor link table
- ManuscriptAuthor additionally stores order (integer) and is_corresponding (boolean)

Author identity is NEVER an input to rubric scoring [A13]. It is metadata the agent tracks but does not read during SCORING phase.
```

### 2.3 Editor

```
Entity: Editor

Attributes:
- id: UUID, primary key, immutable
- external_id: string, required, immutable — the id in the submission system
- name: string, required
- email: string, required, validated RFC 5322
- type: enum [EIC, AE, MANAGING_EDITOR], required, immutable
- active: boolean, default true
- subject_areas: array of string (controlled vocabulary), required for type = AE
- created_at / updated_at: ISO 8601 UTC

Constraints:
- Exactly one Editor with type = EIC is active at any time.
- Exactly three Editors with type = AE are active in MVP (per [SCENARIO]); design tolerates 2–6 for elasticity.
- Exactly one Editor with type = MANAGING_EDITOR is active (per [Q9]).
```

### 2.4 Rubric

```
Entity: Rubric

Attributes:
- id: UUID, primary key, immutable
- version: string, required, immutable, monotonic — e.g. "2026-Q2-v1"
- criterion: enum [SCOPE_FIT, METHODOLOGY_ADEQUACY, NOVELTY_THRESHOLD, PLAGIARISM, BASELINE_QUALITY]
- scoring_definition: text, required — the scale definition per §3
- prompt_template: string, required, immutable once published
- published_at: ISO 8601 UTC, immutable
- published_by: Editor.id, required, must be type = EIC
- active: boolean

Constraints:
- A Rubric version, once published, is immutable.
- Revisions create a new row with an incremented version.
- Every AIRun references the exact Rubric version that produced each sub-score.
```

The EIC is the only role that can publish a Rubric version `[CLAUDE.md §What NOT to do]`.

### 2.5 Review

```
Entity: Review

Attributes:
- id: UUID, primary key, immutable
- manuscript_id: foreign key, required, immutable
- reviewer_type: enum [AI_RUN, EDITOR], required, immutable
- ai_run_id: foreign key to AIRun, nullable, required if reviewer_type = AI_RUN
- editor_id: foreign key to Editor, nullable, required if reviewer_type = EDITOR
- scores: map of criterion → RubricScore, required
- rationale: text, required
- confidence: enum [HIGH, MEDIUM, LOW], required for AI_RUN, nullable for EDITOR
- created_at: ISO 8601 UTC, immutable

RubricScore object:
- criterion: enum (as §2.4)
- value: integer 1..5 inclusive
- evidence: array of EvidenceCitation (section, starting line or heading, short quote, max 300 chars each)
- sub_scores: map, criterion-specific (see §3)
- rubric_version: string, required — the Rubric.version used
```

### 2.6 AIRun

```
Entity: AIRun

Attributes:
- id: UUID, primary key, immutable
- manuscript_id: foreign key, required, immutable
- phase: enum [PARSING, SCORING, AGGREGATED, FINALIZED, ERRORED]
- model_id: string, required — e.g. vendor/model-name
- model_version: string, required — vendor-reported version hash
- prompt_versions: map criterion → Rubric.version, required — exact Rubric used per criterion
- input_hash: SHA-256 of the redacted manuscript + plagiarism report artefact, immutable
- recommended_action: enum [RECOMMEND_REJECT, RECOMMEND_REVISE, RECOMMEND_SEND_TO_PEER_REVIEW, RECOMMEND_ESCALATE], nullable until FINALIZED
- scores: array of RubricScore, nullable until FINALIZED
- confidence_tier: enum [HIGH, MEDIUM, LOW], nullable until FINALIZED
- token_usage: integer, required on completion
- cost_usd: decimal(8,4), required on completion
- started_at / finalized_at: ISO 8601 UTC
- error_reason: string, nullable, required if phase = ERRORED
- redaction_audit: record of what was redacted (section headers, length) [A13]
```

`confidence_tier` roll-up rule (mandatory): computed only at `FINALIZED` as the minimum of the five rubric confidences under ordering `LOW < MEDIUM < HIGH` ("worst-rubric wins"). This field is a summary for editor UI/reporting and does not replace per-rubric confidence checks in §4.

### 2.7 Decision

```
Entity: Decision

Attributes:
- id: UUID, primary key, immutable
- manuscript_id: foreign key, required, immutable
- decided_at: ISO 8601 UTC, immutable
- decided_by: foreign key to Editor, required, immutable (type must be EIC — only EIC finalizes)
- ae_signoff_editor_id: foreign key to Editor, required, immutable (type must be AE)
- ae_signoff_at: ISO 8601 UTC, immutable
- ai_run_id: foreign key, required, immutable — the AIRun that informed this decision
- action: enum [DESK_REJECT, REVISE_AND_RESUBMIT, SEND_TO_PEER_REVIEW, WITHDRAWN], required, immutable
- eic_flipped_ae: boolean, required — true if EIC reversed AE direction
- agreement_with_ai: enum [AE_ENDORSED, AE_AMENDED, AE_OVERRIDDEN] — derived
- eic_viewed_ai_rationale: boolean, required — instrumentation for A14 (did the EIC expand the AI panel?)
- outbound_artefact_uri: string, nullable (set when managing editor sends letter / AE initiates peer review)
```

Decision is immutable once written.

### 2.8 PlagiarismReport

```
Entity: PlagiarismReport

Attributes:
- id: UUID, primary key, immutable
- manuscript_id: foreign key, required, immutable
- source: enum [PUBLISHER_ITHENTICATE, OTHER] — default PUBLISHER_ITHENTICATE [A7]
- similarity_percentage: decimal(5,2), required, 0–100
- report_uri: string, required, immutable — link to the publisher-held artefact
- report_retrieved_at: ISO 8601 UTC
- normalised_summary: structured extract produced by the agent from the raw report (section-level matches, excludes methods + references per industry convention)
```

The agent consumes this artefact; it does not run its own similarity check `[A7]`.

### 2.9 Appeal (minimal, MVP)

```
Entity: Appeal

Attributes:
- id: UUID, primary key, immutable
- manuscript_id: foreign key, required, immutable
- decision_id: foreign key, required, immutable — the Decision appealed
- received_at: ISO 8601 UTC — typically backfilled since appeals arrive by email [Q10]
- outcome: enum [UPHELD, REVERSED, NO_RESPONSE], required once handled
- outcome_at: ISO 8601 UTC, nullable
- reversal_cited_criteria: array of criterion enum — if outcome = REVERSED, which rubric(s) the reversal was grounded in [Q10: "novelty or scope"]
- ai_run_id_at_decision: foreign key — so M3 can retroactively measure whether the original AIRun flagged the concern the reversal cited [A16]
```

MVP stores Appeal records; it does not generate or process appeal emails.

---

## 3. Rubrics

Each rubric is the core IP of the system. Every definition below is grounded in `[Q7]` — the EIC's case-based articulation — and adapted to a 1–5 scale where **1 is clear fail, 5 is clear pass, 3 is the honest grey middle**. The scale is deliberately coarse; the EIC was explicit in `[Q7]` that cases, not scores, are the right frame.

### 3.1 Scope fit

**Definition.** The paper is within the journal's audience and publishable article types.

**Inputs to scorer.** Title, abstract, introduction, keywords, redacted conclusions. Plus: retrieval over the journal's last 24–36 months of published titles + abstracts (cached embeddings, `[A3]`).

**Scale.**


| Value | Meaning      | Anchor case from `[Q7]`                                                                                    |
| ----- | ------------ | ---------------------------------------------------------------------------------------------------------- |
| 1     | Clear fail   | Pure-math proof with no statistical application; ML-engineering paper with no inferential content.         |
| 2     | Leaning fail | Statistical content present but applied to a domain no recent issue covers, and no argument for relevance. |
| 3     | Grey middle  | Borderline relevance to current readership; could go either way.                                           |
| 4     | Leaning pass | Clearly in scope of a recent issue's topic, minor mismatch of article type or framing.                     |
| 5     | Clear pass   | Statistical method applied in a domain the readership works in; matches recent content mapping.            |


**Sub-scores produced.** `audience_alignment`, `recent_content_match`, `article_type_match`. Each reported on the same 1–5 scale with one-line evidence.

**Confidence emission.** `HIGH` if `audience_alignment` and `recent_content_match` agree within 1 point; `MEDIUM` otherwise; `LOW` if the retrieval returned < 3 relevant corpus hits.

**Evidence format.** Each sub-score cites either the paper (section + short quote, ≤ 300 chars) or the journal corpus (article id + title + similarity score).

### 3.2 Methodology adequacy

**Definition.** No fatal flaw in the statistical methodology as evidenced by the paper itself. *"'Adequate' is not 'perfect' — desk is for what peer review cannot fix."* `[Q7]`.

**Inputs to scorer.** Methods section, results section, supplementary data statement.

**Scale.**


| Value | Meaning      | Anchor case from `[Q7]`                                                                                        |
| ----- | ------------ | -------------------------------------------------------------------------------------------------------------- |
| 1     | Clear fail   | Hypothesis test on data that plainly violates its assumptions with no acknowledgement; simulation with n=1.    |
| 2     | Leaning fail | Major methodological gap (no sensitivity analysis, missing assumption check) that peer review cannot repair.   |
| 3     | Grey middle  | Methodology defensible but underspecified; sensitivity analysis absent but data look robust.                   |
| 4     | Leaning pass | Stated assumptions, partial sensitivity analysis, honest empirical argument.                                   |
| 5     | Clear pass   | Assumptions stated, checked, or justified; sensitivity analysis present; methodology appropriate to the claim. |


**Sub-scores produced.** `assumptions_stated`, `assumption_validation`, `sample_size_adequacy`, `missing_data_handling`, `reporting_guideline_compliance` (CONSORT / STROBE / PRISMA as applicable).

**Confidence emission.** `HIGH` if the paper explicitly cites and follows a reporting guideline; `MEDIUM` in most cases; `LOW` if the paper is in a format the scorer cannot map to a guideline (e.g. methods paper with no data).

### 3.3 Novelty threshold

**"The one I'm most cautious on, because of the prize paper."** `[Q7]`. This is the rubric where the EIC's explicit preference is **false-accept over false-reject** — a borderline paper goes through on novelty grounds `[Q7]`. The spec codifies that preference.

**Inputs to scorer.** Introduction (especially "knowledge gap" paragraph), related-work section, reference list, redacted conclusions.

**Scale.**


| Value | Meaning      | Anchor case from `[Q7]`                                                                                       |
| ----- | ------------ | ------------------------------------------------------------------------------------------------------------- |
| 1     | Clear fail   | Visibly a repackaging with no new insight — and even here, hedge: applications sometimes **are** the novelty. |
| 2     | Leaning fail | Re-parameterisation of prior work with no new application or finding.                                         |
| 3     | Grey middle  | New application of a known method, debatable whether it advances the field.                                   |
| 4     | Leaning pass | States what's new, cites current literature, not a re-parameterisation.                                       |
| 5     | Clear pass   | Clearly states a knowledge gap, fills it, references are current (< 5 years), advances or refines the field.  |


**Sub-scores produced.** `gap_statement_present`, `literature_currency` (average age of references), `contribution_articulated`, `so_what_passed`.

**Surfacing rule** (per `[Q11]`): the AI rationale for novelty **must quote the paper's own claimed contribution** in the evidence block. This is the single piece of information the EIC reverses appeals on `[Q10]`.

**Confidence emission.** `HIGH` if gap statement is present and contribution is explicitly claimed in the introduction; `LOW` if the rubric is being applied to a paper whose introduction does not include a gap paragraph (in which case the AI is guessing — and that guess is the worst place to ever auto-reject).

### 3.4 Plagiarism

**"The most binary check."** `[Q7]`. This rubric consumes the existing `PlagiarismReport` `[A7]`.

**Inputs to scorer.** `PlagiarismReport.similarity_percentage`, `PlagiarismReport.normalised_summary` (section-level matches with Methods + References excluded per industry convention), the paper's own reference list.

**Scale.**


| Value | Meaning                                                                                                         |
| ----- | --------------------------------------------------------------------------------------------------------------- |
| 1     | Clear fail. Literal reuse without citation OR substantial self-plagiarism confirmed in Introduction/Discussion. |
| 2     | Leaning fail. >25% similarity with matches concentrated outside Methods + References.                           |
| 3     | Grey middle. 20–25% similarity; requires human scan.                                                            |
| 4     | Leaning pass. <20% similarity with properly-cited reuse.                                                        |
| 5     | Clear pass. Properly cited reuse or none.                                                                       |


Plagiarism scores are reported **unaggregated** — that is, they are **not** averaged into any composite score. See §4.

**Confidence emission.** Always `HIGH` for score 5 (no matches); `MEDIUM` for scores 2–4; `LOW` for score 1 if the report is absent or old.

### 3.5 Baseline quality (writing)

**"The softest check; peer review asks for rewrites."** `[Q7]`. A paper is not desk-rejected for prose issues alone unless the prose makes the science unreviewable.

**Inputs to scorer.** Abstract, methods section sampling, figure captions (if extractable).

**Scale.**


| Value | Meaning      | Anchor case from `[Q7]`                                                                   |
| ----- | ------------ | ----------------------------------------------------------------------------------------- |
| 1     | Clear fail   | Can't tell from the abstract what was done; figures unreadable or missing.                |
| 2     | Leaning fail | Substantial readability barrier; peer reviewer would spend effort on form before content. |
| 3     | Grey middle  | Rough in places; a peer reviewer could engage with rewrites.                              |
| 4     | Leaning pass | Clear abstract, usable figures, minor style issues.                                       |
| 5     | Clear pass   | Reviewer can engage on first read.                                                        |


**Sub-scores.** `abstract_legibility`, `structure_imrad_compliance`, `figure_legibility`, `anonymisation_integrity` (for double-blind; checks accidentally-left author metadata in file properties).

**Confidence emission.** `HIGH` for scores 4–5; `MEDIUM` for 3; `LOW` for 1–2 (because these are the cases where the scorer itself may be reading a barely-readable paper).

### 3.6 Aggregation into a recommended action

**Not a weighted sum.** A weighted sum would bury exactly the signals the EIC cares about. Instead: a **rule table**.

Aggregation guard (mandatory, evaluated before table rows): if plagiarism confidence is `LOW`, `recommended_action` cannot be `RECOMMEND_SEND_TO_PEER_REVIEW`; any table outcome that would otherwise produce `RECOMMEND_SEND_TO_PEER_REVIEW` is forced to `RECOMMEND_ESCALATE`.


| Condition                                                                      | Recommended action                                                                                                                                                  |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Plagiarism = 1                                                                 | `RECOMMEND_REJECT` (always, regardless of other scores)                                                                                                             |
| Plagiarism = 2 OR 3                                                            | `RECOMMEND_ESCALATE` (EIC-priority on this one)                                                                                                                     |
| Methodology = 1 AND plagiarism ≥ 4                                             | `RECOMMEND_REJECT`                                                                                                                                                  |
| Methodology = 2 AND scope ≥ 3 AND novelty ≤ 3                                  | `RECOMMEND_REVISE`                                                                                                                                                  |
| Scope = 1                                                                      | `RECOMMEND_REJECT`                                                                                                                                                  |
| Scope = 2 AND novelty ≤ 3                                                      | `RECOMMEND_REJECT`                                                                                                                                                  |
| Novelty = 5 AND methodology ≥ 3 AND scope ≥ 3 AND plagiarism ≥ 4               | `RECOMMEND_SEND_TO_PEER_REVIEW`                                                                                                                                     |
| Novelty = 5 AND any(methodology, scope, plagiarism) < 3                        | `RECOMMEND_ESCALATE` (the old draft's "auto-approve" rule is explicitly disallowed; high novelty paired with a red flag goes to humans with both signals prominent) |
| Baseline quality = 1 AND others ≤ 3                                            | `RECOMMEND_REJECT`                                                                                                                                                  |
| All of [scope ≥ 4, methodology ≥ 3, novelty ≥ 3, plagiarism ≥ 4, baseline ≥ 3] | `RECOMMEND_SEND_TO_PEER_REVIEW`                                                                                                                                     |
| Otherwise                                                                      | `RECOMMEND_REVISE`                                                                                                                                                  |


Baseline quality = 1 never alone triggers reject when other rubrics are strong — that is a rewrite request, not a desk reject `[Q7]`.

The rule table is stored as configuration, versioned with `Rubric`, and changes require EIC publication.

**Note on aggregation in model (A).** Since the AE and EIC sign every paper regardless `[Q3]`, `recommended_action` is the starting point for AE review, not an autonomous decision. The AE is free to override. The rule table exists to (a) give the AE a defensible starting point, (b) route exotic cases (plagiarism flags, novelty=5 with red flags) to `RECOMMEND_ESCALATE` so they appear in the EIC's high-priority view on the weekend batch.

---

## 4. Decision logicTODO

All decision logic in the agent terminates at `RECOMMEND_`*. No decision is final until a Decision row is written per §2.7.

Mandatory escalation paths (AI sets `recommended_action = RECOMMEND_ESCALATE`, which surfaces the paper in the EIC's priority view):

- Any plagiarism score ≤ 3 `[Q7 "most binary"]`
- Novelty = 5 paired with methodology ≤ 3 or scope ≤ 3 or plagiarism ≤ 3
- Confidence tier = LOW on scope or methodology (the scorer doesn't trust itself; the EIC should see the paper)
- Plagiarism confidence = LOW (including missing plagiarism report on §6.2 404 or stale report)
- Conflict-of-interest signal detected (author affiliation matches an editor's institution — detected post-sign-off because the agent is blinded at scoring time; see §5)
- Duplicate submission detected via `document_hash` match to a prior WITHDRAWN or `DESK_REJECT` record

---

## 5. Process flow (TO-BE)

Grounded in `[Q9]`, adapted to Model A `[Q3]` and the delegation boundaries from `02-delegation-analysis.md`.

1. **Author submits** via the submission system web UI. (Out of scope for the agent.)
2. **Managing editor** performs sanity check, triggers publisher plagiarism screen, assigns one of three AEs by subject area. SLA ~1 working day `[Q9]`.
3. **Agent ingestion.** Submission system emits event `ae_assigned` on state transition; agent subscribes. Agent creates `AIRun` and moves `Manuscript.status` to `AI_PARSING`.
4. **Redacted parse.** Agent extracts canonical sections (title, abstract, intro, methods, results, discussion, references); strips author block; computes `document_hash`. If parse or redaction fails → `AI_PROCESSING_ERROR`; managing editor notified after 2 retries.
5. **Rubric scoring.** Five scorers run (§3) in parallel. Plagiarism scorer consumes `PlagiarismReport` artefact fetched from submission system. If no report exists, plagiarism runs LOW confidence and the aggregation guard in §3.6 forbids `RECOMMEND_SEND_TO_PEER_REVIEW` (routing to `RECOMMEND_ESCALATE` when needed).
6. **Aggregation.** Rule table §3.6 maps scores to `recommended_action`. `AIRun` finalized; `Manuscript.status → AI_RECOMMENDED`.
7. **Post to AE queue.** AE receives a structured view: recommendation, per-rubric score with evidence, confidence tier, and the paper's own claimed contribution (novelty-surfacing rule `[Q11]`). **No author identity is shown in this view.**
8. **AE action.** Within 3 working days, AE clicks one of: `Endorse`, `Amend` (with structured form per rubric), `Override` (flip direction with required free-text). AE sees author identity here, after their scoring-time decision is committed.
9. **Conflict-of-interest check** runs at step 8, after author identity is available. If detected, `Manuscript.status → AE_REASSIGNED`; managing editor reassigns.
10. **EIC weekend batch.** EIC sees a paginated list grouped by recommended_action and by AE; priority items (escalations, novelty=5 flags) on top. Default view shows AE decision + AE note. AI rationale collapsed by default (`[A14]`: AI must not be the default tiebreaker). If EIC clicks to expand AI panel, the event is logged on Decision.
11. **EIC sign-off.** EIC clicks `Sign` or `Flip` (with required reason). Decision row created, immutable.
12. **Outbound.** If `DESK_REJECT`, managing editor sends letter from template (EIC signature). If `SEND_TO_PEER_REVIEW`, AE initiates reviewer matching (existing workflow). Agent's involvement ends.
13. **Appeal (out-of-band).** Author emails EIC `[Q10]`. EIC handles, logs outcome in Appeal entity `[§2.9]`. If reversed, reversal is linked back to the AIRun for M3 `[A16]`.

---

## 6. Integration contracts

### 6.1 Submission system event feed

**Direction:** inbound.
**Endpoint:** `POST /webhooks/desk-review-agent/events` (published by submission system to agent).
**Auth:** HMAC-SHA256 signature in `X-Signature` header; shared secret rotated quarterly, stored in secrets manager.
**Event schema:**

```json
{
  "event_type": "ae_assigned" | "manuscript_withdrawn" | "decision_finalized_externally",
  "event_id": "UUID",
  "emitted_at": "ISO 8601 UTC",
  "manuscript_external_id": "string",
  "ae_external_id": "string, present on ae_assigned"
}
```

**Timeout:** agent must ack (HTTP 202) within 5 seconds.
**Retry:** submission system retries with exponential backoff up to 10 minutes; idempotent by `event_id`.
**Fallback:** if no events arrive for > 2 hours during business hours, alert ops (heartbeat check).

**Open item** `[TODO — validate A15 in session 2]`: does the web system actually expose a webhook at this transition, or does agent need to poll `/manuscripts?status=ae_assigned&since=...`? Polling is acceptable fallback at 5-minute cadence.

### 6.2 Submission system — manuscript + plagiarism retrieval

**Direction:** outbound, agent-initiated.
**Endpoints:**

- `GET /manuscripts/{external_id}` — returns manuscript metadata + `document_uri`
- `GET /manuscripts/{external_id}/plagiarism-report` — returns `PlagiarismReport` or 404 if unavailable
- `GET /manuscripts/{external_id}/document` — streams PDF/DOCX bytes
- `POST /manuscripts/{external_id}/recommendations` — posts AIRun output for AE view

**Auth:** OAuth2 client credentials flow; agent has a dedicated service account.
**Timeout:** 30 seconds on document download; 5 seconds on metadata.
**Retry:** on 5xx, three retries with exponential backoff (1s, 2s, 4s). On 4xx, no retry; escalate.
**Rate limit:** 20 requests per second agent-side (submission system docs `[TODO — validate]`).
**Fallback:** if document download fails after retries, `AI_PROCESSING_ERROR`; managing editor notified.

### 6.3 LLM provider

**Gated on** `[A1]` — vendor cannot be named until publisher's legal signs a contract that includes:

- No training on inputs
- Bounded retention (< 30 days)
- Processing jurisdiction (EU or equivalent per publisher requirements)
- Audit log access

**Endpoint pattern:** `POST {vendor}/v1/messages` (Anthropic-style) or equivalent OpenAI-compatible endpoint.
**Auth:** API key in `Authorization` header; stored in secrets manager; rotated quarterly; never logged.
**Timeout:** 60 seconds per scorer call.
**Retry:** on HTTP 5xx, two retries with backoff (2s, 4s). On HTTP 429, honour `Retry-After`. On HTTP 4xx (other than 429), no retry; log and fail the scorer (aggregation still proceeds with LOW confidence on that rubric).
**Rate limit:** configured per vendor contract; agent enforces internal cap of 10 concurrent calls.
**Cost circuit breaker:** daily USD spend cap (default $40 ≈ 2 days of 1,400/360 = ~4/day × $3 ceiling `[M11]` with safety margin); at 80% of daily cap, emit warning; at 100%, suspend new `AIRun` creations until next UTC day; existing in-flight runs complete.

**Open item** `[TODO — validate A1 in session 2]`: vendor selection.

### 6.4 Publisher plagiarism service (read-only)

**Direction:** outbound read, via submission system §6.2 — the agent does **not** call the plagiarism service directly. This simplifies auth and keeps the existing publisher relationship unchanged `[A7]`.

If §6.2 returns 404 on the plagiarism-report endpoint (screen not yet complete or skipped on resubmission), plagiarism rubric is scored with LOW confidence; by §3.6 aggregation guard this cannot result in `RECOMMEND_SEND_TO_PEER_REVIEW` and is escalated per §4.

### 6.5 Outbound to authors

**None.** MVP. `[02-delegation-analysis.md §5.1]`, `[Q3]`.

### 6.6 Peer-review handoff

**None from the agent.** After `Decision.action = SEND_TO_PEER_REVIEW`, the AE uses the existing submission-system reviewer-matching flow unchanged.

---

## 7. Economics

### 7.1 Cost classification per operation


| Operation                                                      | Cost tier                 | Per-paper estimate                      |
| -------------------------------------------------------------- | ------------------------- | --------------------------------------- |
| Document download + parse                                      | CHEAP                     | ~$0.00                                  |
| Author-block redaction                                         | CHEAP (local)             | ~$0.00                                  |
| Journal-corpus retrieval for scope fit                         | CHEAP (cached embeddings) | ~$0.01                                  |
| Scope fit scoring (1 LLM call)                                 | MODERATE                  | ~$0.30                                  |
| Methodology scoring (1 LLM call, longer context)               | MODERATE                  | ~$0.60                                  |
| Novelty scoring (1 LLM call, introduction + references)        | MODERATE                  | ~$0.40                                  |
| Plagiarism interpretation (1 LLM call on `normalised_summary`) | CHEAP                     | ~$0.10                                  |
| Baseline quality scoring (1 LLM call, abstract + figures)      | CHEAP                     | ~$0.20                                  |
| Aggregation (local rule table)                                 | CHEAP (local)             | ~$0.00                                  |
| **Total per manuscript**                                       |                           | **~$1.60 target; ≤ $3 ceiling** `[M11]` |


### 7.2 Amortisation

Journal-corpus embeddings are refreshed monthly as a batch; amortised cost is trivial per paper.

### 7.3 Circuit breakers

- Per-manuscript cap: $5 (three times typical). If a single AIRun exceeds this mid-run, remaining scorers are skipped with LOW confidence and the paper transitions to `RECOMMEND_ESCALATE`.
- Daily cap: see §6.3.
- Monthly cap: $400 (amortises over ~1,400/12 ≈ 117 papers/month × $3).

---

## 8. Governance

### 8.1 Confidentiality and data residency

Gated on `[A1]`. The agent is permitted to operate only under a vendor contract that publisher's legal has approved. Before any manuscript bytes reach the LLM provider:

- The author block is redacted `[A13]`.
- No acknowledgements or funding-source sections are sent to the LLM.
- `document_hash` is computed pre-redaction for audit uniqueness; hashes never leave the agent's own store.

### 8.2 Audit trail

Immutable, append-only log of every state transition on Manuscript, every AIRun, every Review, every Decision. Log fields per row: `event_time`, `event_type`, `actor` (Editor.id or `SYSTEM` or `AI_RUN.id`), `manuscript_id`, `from_state`, `to_state`, `reason`, `evidence_refs`.

Retention:

- AIRun and Decision records: 7 years (publication archival norm).
- Manuscript redacted artefacts: 3 years post-Decision.
- Raw manuscript bytes: per submission-system policy (agent does not store duplicates).
- Appeal + reversal records: 7 years.

### 8.3 Bias and drift monitoring

Monthly automated report covering:

- AE endorsement rate vs amendment vs override, per AI recommendation direction
- EIC flip rate of AE decisions
- **Override rate by author-seniority proxy** (`A13`) — alerts on ≥ 2σ deviation from rolling mean
- **% of EIC flips where final decision matches AI** (`A14`) — alerts on monotonic upward trend over 3 consecutive months
- Confidence calibration plot (`M4`)
- Rubric-level drift: moving average of score distributions per criterion

### 8.4 Appeal pathway

Unchanged `[Q10]`, `[§2.9]`. Every `Appeal` with `outcome = REVERSED` triggers a retrospective check: did the relevant AIRun at the original decision time flag the cited concern? Result feeds `M3`. The agent does not draft appeal responses.

### 8.5 Non-repudiation

Decision rows are signed with the EIC's identity from the submission system's authn (not a password-level action — the existing login suffices per `[Q9]`). Decision is immutable.

### 8.6 Rubric and prompt versioning

A new Rubric version (§2.4) or prompt-template change does not retroactively alter existing AIRun records. Historical comparisons are always against the Rubric version in force at the time of the run.

---

## 9. What the agent must NOT do

Every item here is either directly sourced to discovery or is a load-bearing guard rail surfaced by this spec. Cross-referenced in `CLAUDE.md §What the Agent Should NOT Do`.

1. **Never produce author-facing communication.** No rejection letters, no acknowledgements, no appeal responses `[Q3]`, `[§5.12]`.
2. **Never score with author identity visible.** Redaction or `AI_PROCESSING_ERROR` are the only two outcomes of the parse phase `[A13]`, `[§2.1.1]`.
3. **Never auto-approve on novelty = 5.** High novelty paired with any red flag routes to `RECOMMEND_ESCALATE`, not to `RECOMMEND_SEND_TO_PEER_REVIEW` `[§3.6]`, `[02-delegation-analysis.md §4.1]`.
4. **Never bypass the AE sign-off step.** Every manuscript must have an AE Review row before EIC sign-off `[§2.7]`, `[Q3]`.
5. **Never bypass the EIC sign-off step.** Every Decision row is signed by an EIC `[Q3]`.
6. **Never be the default tiebreaker in AE-EIC disagreement.** The EIC's default UI hides AI rationale `[A14]`.
7. **Never retry a failed LLM call without logging the cost of each retry attempt** on the AIRun `[§2.6]`.
8. **Never run a plagiarism check of its own.** The agent consumes the publisher's artefact `[A7]`.
9. **Never modify a published Rubric version at runtime.** Rubric publication is an explicit human operation by the EIC `[§2.4]`.
10. **Never write to or modify submission system records outside the documented POST endpoint** (§6.2).
11. **Never exceed the daily cost circuit breaker** (§6.3) without a human operator explicitly lifting it.
12. **Never produce a Decision row** — Decisions are human-produced (§2.7).
13. **Never infer author seniority from the author block for use in scoring or recommendation generation.** Author identity is a sign-off-time artefact, not a scoring-time input `[A13]`.

---

## 10. Open items for session 2 (mirrored in `05-assumptions-and-unknowns.md`)

- `A1` — confirm vendor; legal sign-off.
- `A2` / `A16` — data probe with managing editor on historical decisions + appeal-reversals.
- `A6` — text-only artefact confirmation + registered-report posture.
- `A10` false-reject side — agree a measurable signal for the unmeasured side of failure mode 1.
- `A13` / `A14` — UX validation of blinded scoring + disagreement-flow-UI with EIC + at least one AE.
- `A15` — confirm submission system integration pattern (webhook vs polling) and `ae_assigned` event availability.
- Unresolved `[Q3 surfaced-but-not-asked]`: who signs off during EIC absence (holiday, illness)?

