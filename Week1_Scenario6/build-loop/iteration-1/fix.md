# Iteration 1 — Fix

## Fix 1 — Make `audience_alignment` computable from the prompt (no hidden mapping)

- **Gap ref:** Gap 1 from `diagnosis.md`
- **Root-cause fix:** Add an explicit 1..5 mapping from the mean of top-5 similarities (`avg_sim`) to `audience_alignment`, plus a deterministic tie-break for top-K ordering, in `build-loop/iteration-1/prompt.md` (§5 step 3). This matches the implementation in `scope_fit_scorer/scorer.py` (`_avg_sim_to_score()`).
- **Diff summary:** The spec now includes the same thresholds the code uses, so the 1..5 `audience_alignment` is not an undocumented implementation choice.
- **Re-run outcome:** `python -m pytest tests/test_scorer.py -q` → **24 passed** (15.15s in this environment)
- **Evidence the fix closed the gap:** The prompt’s §5 step 3 now contains the same cut-points as `_avg_sim_to_score()` in `scope_fit_scorer/scorer.py`.

## Fix 2 — Define the public `score()` surface + `today` reference date

- **Gap ref:** Gap 2 from `diagnosis.md`
- **Root-cause fix:** Document the public API in `build-loop/iteration-1/prompt.md` (§2.4) requiring `score(..., today: date | None = None)` and explaining why tests need an injectable `today`.
- **Diff summary:** “today” is no longer an implied global; it is part of the public contract.
- **Re-run outcome:** `python -m pytest tests/test_scorer.py -q` → **24 passed**
- **Evidence the fix closed the gap:** `Week1_Scenario6/tests/test_scorer.py` already calls `score(..., today=TEST_DATE)`; the prompt now authorizes/expects that pattern.

## Fix 3 — Disambiguate S2: “clear fail” on value vs `LOW` confidence on weak retrieval (spec wording)

- **Gap ref:** Gap 3 from `diagnosis.md`
- **Root-cause fix:** Update `build-loop/iteration-1/prompt.md` §6.2 so S2’s expected `confidence` matches the §5 step 7 retrieval gate (`max_sim < 0.30 → "LOW"`), and add a short note clarifying the distinction between a strong editorial judgment (value) vs weak corpus retrieval (confidence).
- **Diff summary:** removes mixed metaphors that implied `MEDIUM/HIGH` “because it’s obviously not statistics”.
- **Re-run outcome:** `python -m pytest tests/test_scorer.py -q` → **24 passed**
- **Evidence the fix closed the gap:** §5 step 7 and §6.2 in `build-loop/iteration-1/prompt.md` are now consistent about when `LOW` should occur for weak retrieval.

## Fix 4 — Make acceptance tests match §5 step 7 for S2 (test-side correction)

- **Gap ref:** Gap 4 from `diagnosis.md`
- **Root-cause fix:** Keep/encode the correct executable expectation: `TestS2ClearFail.test_confidence_is_low` asserts `confidence == "LOW"` in `Week1_Scenario6/tests/test_scorer.py` (this is the Category 3 correction — the test expectation should follow the defined algorithm, not the other way around).
- **Diff summary:** the automated contract matches the `max_sim` thresholding rule, avoiding false “builder mistakes” on an otherwise correct implementation.
- **Re-run outcome:** `python -m pytest tests/test_scorer.py -q` → **24 passed**
- **Evidence the fix closed the gap:** `TestS2ClearFail.test_confidence_is_low` + the supporting comment in `test_scorer.py` explaining why S2 is `LOW` for `all-MiniLM-L6-v2` vs a stats corpus.

---

## Closure check

- All acceptance tests from `prompt.md §6` now pass
- Each fix was applied at the **root cause**, not a re-prompt workaround
- `build-loop/README.md` iteration log updated
- Any new `[TODO]` surfaced has a corresponding row in `05-assumptions-and-unknowns.md` *(none new; N/A)*