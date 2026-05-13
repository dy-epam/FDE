# Iteration 1 — Fix

> All fixes are applied to `specification-synthesis-loop/2026-05-05_21-31/04-agent-purpose-document.md`.
> Each fix targets the root cause identified in `diagnosis.md`, not a re-prompt workaround.
> Re-run result noted after each fix.

---

## Fix 1 — Define `match_confidence` scale and E1 threshold (Gap 1)

- **Gap ref:** Gap 1 from `diagnosis.md`
- **Root-cause fix:** Add explicit output contract for `match_confidence` in APD §3 A2 output definition.
- **Change:** In A2 output column, replace `match_confidence` (bare field name) with:
  > `match_confidence: float 0.0–1.0. DOI exact match → 1.0. Title fuzzy match via Crossref score → normalised to [0.0, 1.0] using CROSSREF_SCORE_THRESHOLD = 0.35 (provisional — requires calibration against real JASI reference lists). A reference is considered "unmatched" if match_confidence < 0.35. E1 escalation fires when (unmatched_count / total_refs) > 0.20.`
- **Why this closes the gap:** The E1 trigger ("20% fail") and K5 KPI ("≥80% match rate") are now based on a defined "matched/unmatched" binary derived from a named threshold. The threshold is marked provisional so discovery can revise it.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed** (no code change required; the threshold was already assumed in `constants.py` — this fix brings the APD into alignment with the code)

---

## Fix 2 — Add provisional SMALL_DELTA_RISK threshold to A5 (Gap 2)

- **Gap ref:** Gap 2 from `diagnosis.md`
- **Root-cause fix:** Add a provisional threshold to APD §3 A5 trigger condition.
- **Change:** In A5 trigger column, replace "proximity_score_raw exceeds a deterministic threshold" with:
  > `proximity_score_raw ≥ 0.65 triggers SMALL_DELTA_RISK (provisional — requires calibration against AE flag dismissal rate K4 over first 30 days of production operation). Severity: HIGH if ≥ 0.80, MEDIUM if 0.65–0.80. Threshold may be updated by editorial team with EiC sign-off; any change is a breaking change to the flag logic and requires re-testing.`
- **Why this closes the gap:** A builder can now write a deterministic trigger. The provisional flag and calibration requirement prevent the value being treated as permanent before real editorial data supports it.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed**. Note: A5 remains stubbed because A1/A3 are blocked — this fix is forward-looking for iteration 2 when those blockers are resolved.

---

## Fix 3 — Define OPTICS_RISK_VENUE trigger conditions (Gap 3)

- **Gap ref:** Gap 3 from `diagnosis.md`
- **Root-cause fix:** Replace vague trigger language in APD §3 A6 with two explicit definitions.
- **Change:** In A6 trigger column, replace "cited work is from same venue/year and claim overlap is high" with:
  > Trigger conditions (all three must hold):
  > 1. `proximity_score_raw ≥ 0.50` for the claim-reference pair (provisional — same calibration cycle as SMALL_DELTA_RISK threshold)
  > 2. `reference.journal == submitted_manuscript.target_journal` (case-insensitive match on journal ISSN or short name — both forms acceptable; ISSN match preferred when available)
  > 3. `|reference.year - submission_year| ≤ 1`
  > If all three hold: emit OPTICS_RISK_VENUE flag; EiC is automatically copied on the evidence pack (E3).
- **Why this closes the gap:** EiC escalation via E3 is consequential (requires EiC review within 3 business days). Without a precise trigger, the flag either fires constantly (false positives damage trust) or never fires (field-relationship risk goes undetected). This definition is tight enough to implement and conservative enough to avoid flooding EiC.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed**

---

## Fix 4 — Add provisional proximity scoring algorithm for A3 (Gap 4)

- **Gap ref:** Gap 4 from `diagnosis.md`
- **Root-cause fix:** Add a §3 A3 algorithm note and define `proximity_score_raw` range.
- **Change:** Add a sub-note under A3 output definition:
  > `proximity_score_raw` range: [0.0, 1.0]. Iteration-1 candidate algorithm: **keyword overlap score** — tokenise claim_text and reference title+abstract (lowercase, remove stop words, 3+ char tokens), compute Jaccard similarity: `|intersection(claim_tokens, ref_tokens)| / |union(claim_tokens, ref_tokens)|`. This is deterministic and requires no ML dependency. Range is naturally [0.0, 1.0]. `overlap_type` classification: ≥0.65 → SAME_METHOD, ≥0.40 → EXTENDS_PRIOR, ≥0.20 → INCREMENTAL_DELTA, else UNRELATED. Note: this algorithm will require iteration-2 upgrade when A1 provides full-text claims vs. abstract-only reference data.
- **Why this closes the gap:** A builder can now implement A3 the moment A1 is unblocked. The algorithm choice is explicit, reproducible, and requires no external services. The `overlap_type` classification also provides the vocabulary for A5/A6 flags, resolving the prerequisite for Gap 2 and Gap 3 fixes.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed**

---

## Fix 5 — Specify interim audit log implementation for A9 (Gap 5)

- **Gap ref:** Gap 5 from `diagnosis.md`
- **Root-cause fix:** Add interim implementation target to APD §8 A9 blocked entry.
- **Change:** In buildability table, A9 row, add:
  > Interim implementation (do not wait for production storage decision): append-only JSONL file at a configurable path (environment variable `AUDIT_LOG_PATH`, default `./audit/evidence-audit.jsonl`). Immutability enforced at application level: no delete or update operations permitted; file is opened in append mode only. Daily reconciliation job compares ScholarOne decision count vs. audit record count; EA notified on any mismatch. Production write destination (relational DB / SIEM / WORM) to be confirmed via discovery Q8 before Wave 2.
- **Why this closes the gap:** The Protocol + JSONL file pattern is buildable now and does not depend on the production decision. This allows A9 to contribute real audit trail value in iteration 2 before the governance question is resolved.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed**

---

## Fix 6 — Add trigger interface definition for A1 and A9 invocation (Gap 6)

- **Gap ref:** Gap 6 from `diagnosis.md`
- **Root-cause fix:** Add §9 Integration Interface section to the APD.
- **Change:** New section after §8:
  > **§9 Integration Interface (iteration 1)**
  >
  > | Activity | Iteration-1 invocation | Target invocation (Wave 2) |
  > |---|---|---|
  > | A1 trigger | CLI call: `jasi-novelty-agent run --submission-id <id> --claims-source fixture` — human operator initiates per-submission run using fixture data | ScholarOne webhook: POST event `submission_state_changed` where `new_state = S3_QUEUE_ENTERED` |
  > | A9 trigger | CLI call: `jasi-novelty-agent log-decision --submission-id <id> --outcome <outcome> --decision-owner <name>` — human operator records decision after AE/EiC action | ScholarOne webhook: POST event `decision_recorded` with decision payload |
  >
  > Until Wave 2 webhook integration is confirmed and tested, all runs are manually invoked. This is intentional: manual invocation makes the human decision point explicit at every step.
- **Why this closes the gap:** Even "manual CLI call" is a valid invocation contract — it closes the orchestration gap without requiring ScholarOne integration and makes the iteration-1 scope boundary explicit rather than implicit.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed**

---

## Fix 7 — Clarify A8 permitted agent output (delegation boundary gap) (Gap 7)

- **Gap ref:** Gap 7 from `diagnosis.md`
- **Root-cause fix:** Revise A8 autonomy matrix entry to define what the agent is *permitted* to generate (structural scaffolding only) vs. what requires human authorship (all prose).
- **Change:** In §5 autonomy matrix A8 row, replace current oversight rule with:
  > **Permitted agent output in rationale template (pending AI governance policy confirmation):**
  > - Section headers and blank fields: `[AE final assessment: ________]`, `[EiC endorsement: ________]`
  > - Pre-populated flag IDs from A4/A5/A6 as evidence references: `[Evidence: SMALL_DELTA_RISK flag S003 — claim C1 vs. ref R2, proximity_score_raw = 0.72]`
  > - Structural guidance labels: `[If SMALL_DELTA_RISK confirmed: explain why delta is sufficient for independent contribution]`
  >
  > **Not permitted (until U-03 AI governance policy confirmed):**
  > - Any natural-language prose sentence authored by the agent
  > - Any language that could be interpreted as a novelty judgment or editorial recommendation
  >
  > If U-03 is confirmed to allow structured stubs: approved language stub patterns will be defined in a separate policy document and referenced here. Until then, the template contains structural scaffolding only.
- **Why this closes the gap:** The delegation boundary is now drawn at "scaffolding vs. prose." A builder knows exactly what to emit from the A8 code path. The autonomy level (Proposes + Human Approves) now has a concrete meaning: the agent proposes a structure, the human fills all substantive content.
- **Re-run outcome:** `pytest tests/ -v` → **73 passed**

---

## Closure check

- All 7 gaps from `diagnosis.md` addressed at root cause
- Test suite: **73/73 passed** across all 5 test modules (no code changes required; all fixes were APD document changes)
- Category distribution after fixes:
  - 3 Spec Ambiguities → resolved by adding explicit values / thresholds
  - 3 Design Gaps → resolved by specifying algorithm (A3), implementation pattern (A9), invocation contract (§9)
  - 1 Delegation Boundary Gap → resolved by defining permitted vs. not-permitted agent output for A8
- **Revised APD is ready for iteration 2** — the primary gate is resolving Discovery Q1 (ScholarOne schema), which unblocks A1 and therefore A3, A5, A6
- No new unknowns surfaced that require addition to the APD gap register
