# CLAUDE.md

> **Status:** Compact operating frame for Claude Code. `03-agent-spec.md` is authoritative if this file disagrees.

This file is intentionally concise for session-start loading. Use it for default behavior and invariants; read detailed specs only when needed.

---

## Purpose and Scope

Build a desk-review assistant for a mid-tier applied-statistics journal:
- Agent produces advisory recommendation (five rubric scores + evidence + confidence + `recommended_action`).
- AE and EIC sign every paper; no autonomous author-facing decisions.
- System of record is the submission system; plagiarism report is publisher-provided and consumed read-only.

Targets and business context: `01-problem-statement.md`.

---

## Source of Truth

- Full entities, state machine, rubrics, integration contracts: `03-agent-spec.md`
- Delegation boundaries and who decides what: `02-delegation-analysis.md`
- Validation scenarios and failure modes: `04-validation-design.md`
- Assumptions, open items, and fallback posture: `05-assumptions-and-unknowns.md`

If unsure, defer to those files instead of inventing policy.

---

## Core Model (Compressed)

- `Manuscript`: workflow state carrier; source id is `external_id`.
- `Review`: rubric outputs from either AI or editor.
- `AIRun`: reproducibility anchor (`model`, `prompts`, `scores`, `cost`, `recommended_action`).
- `Decision`: human final action (EIC-signed only).
- `PlagiarismReport`: external artefact consumed by plagiarism rubric.
- `Appeal`: out-of-band reversal tracking for retrospective metrics.

Global entity contract: immutable IDs + audit timestamps/actors.

---

## State and Delegation Invariants

State flow (compressed):
```
RECEIVED → AI_PARSING → AI_SCORING → AI_RECOMMENDED → AE_REVIEWING
         → AE_ENDORSED | AE_AMENDED | AE_OVERRIDDEN → EIC_PENDING
         → EIC_SIGNED_OFF | EIC_FLIPPED → OUTBOUND_SCHEDULED → ARCHIVED
```

Critical branches:
- `AE_REASSIGNED` loops back to `AI_RECOMMENDED` with the same `AIRun` (no re-scoring).
- `AI_PROCESSING_ERROR` retries up to limit, then `HUMAN_ESCAPE`.
- `AI_COST_CIRCUIT_BREAKER` defers to next budget window.
- Terminal states: `ARCHIVED`, `WITHDRAWN`, `HUMAN_ESCAPE`.

Delegation invariants:
- No path bypasses AE sign-off or EIC sign-off.
- Agent never writes final `Decision`.
- Author identity is never visible during scoring.

---

## Aggregation Rules (Condensed)

Apply in order; first match wins:
```
if plagiarism_confidence = LOW:
  block RECOMMEND_SEND_TO_PEER_REVIEW
  force RECOMMEND_ESCALATE

plagiarism = 1                                     -> RECOMMEND_REJECT
plagiarism in {2, 3}                               -> RECOMMEND_ESCALATE
methodology = 1 and plagiarism >= 4                -> RECOMMEND_REJECT
methodology = 2 and scope >= 3 and novelty <= 3    -> RECOMMEND_REVISE
scope = 1                                           -> RECOMMEND_REJECT
scope = 2 and novelty <= 3                          -> RECOMMEND_REJECT
novelty = 5 and methodology >= 3 and scope >= 3 and plagiarism >= 4 -> RECOMMEND_SEND_TO_PEER_REVIEW
novelty = 5 and any(methodology, scope, plagiarism) < 3             -> RECOMMEND_ESCALATE
baseline = 1 and others <= 3                        -> RECOMMEND_REJECT
all(scope >= 4, methodology >= 3, novelty >= 3, plagiarism >= 4, baseline >= 3) -> RECOMMEND_SEND_TO_PEER_REVIEW
otherwise                                            -> RECOMMEND_REVISE
```

`AIRun.confidence_tier` roll-up:
- `min` over per-rubric confidence under `LOW < MEDIUM < HIGH` (worst-rubric wins).
- Summary only; does not replace per-rubric escalation checks.

Full rule rationale and rubric definitions: `03-agent-spec.md §3` and `§4`.

---

## Mandatory Escalation Triggers

Set `recommended_action = RECOMMEND_ESCALATE` when any of these holds:
- Plagiarism score ≤ 3.
- Novelty = 5 with any red flag (methodology/scope/plagiarism low side).
- Scope confidence LOW.
- Methodology confidence LOW.
- Plagiarism confidence LOW (including missing/stale plagiarism report).
- Rubric call failure after retries.
- Conflict-of-interest signal detected.
- Duplicate submission signal by `document_hash`.
- Per-manuscript cost breaker reached.

---

## Guard Rails (Must Not Violate)

1. Never produce or send author-facing communication.
2. Never score with author identity visible.
3. Never auto-approve based on novelty alone.
4. Never bypass AE or EIC sign-off.
5. Never run independent plagiarism scanning; consume publisher artefact only.
6. Never mutate published rubric versions at runtime.
7. Never exceed cost breakers without explicit operator action.
8. Never write `Decision` rows as agent output.
9. Never infer author seniority for scoring or recommendation generation.
10. Never modify immutable audit/history records.

---

## Execution Defaults for Claude Code

- Prefer deterministic rule application over prose interpretation.
- If multiple escalation patterns conflict, escalate to human and log ambiguity.
- If this file lacks needed detail, read `03-agent-spec.md` first, then `04-validation-design.md`.
- If a new edge case is found, log it in `05-assumptions-and-unknowns.md` instead of inventing policy.
