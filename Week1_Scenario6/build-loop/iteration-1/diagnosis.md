# Iteration 1 — Diagnosis

## Gap 1 — `audience_alignment` 1..5 mapping missing from the algorithm

- **What was asked:** Implement §5 step 3: embed manuscript vs corpus, take `top_k=5`, and produce a 1..5 `audience_alignment` aligned to the 1..5 “scope fit” scale in §4.
- **What got built:** The implementation mapped **`avg_sim` over the top-5** similarities to 1..5 using explicit cut-points in code, documented in `output.md` as A1 and implemented as `_avg_sim_to_score()` in `scope_fit_scorer/scorer.py`.
- **Evidence:** The standalone `prompt.md` originally described retrieval mechanics but did not state how to convert similarities into a discrete 1..5 (recorded in `output.md` §3 row A1).
- **Category:** 1 — Spec Ambiguity
- **Root cause:** A missing “similarity → rubric value” function is a core part of the contract; without it, the builder must guess thresholds.
- **Fix location:** `build-loop/iteration-1/prompt.md` (§5 step 3) + (traceability) `output.md` §3-A1

## Gap 2 — “last 24 months from today” without a defined `today` / public entry point

- **What was asked:** Compute recency using a 24-month window anchored on “today” (and keep tests deterministic).
- **What got built:** `score(..., today: date | None = None)` with production defaulting to “real now”, and tests using a fixed `TEST_DATE`. Implemented in `scope_fit_scorer/scorer.py` (`score()`, `_cutoff_date()`), exercised throughout `Week1_Scenario6/tests/test_scorer.py`.
- **Evidence:** `output.md` §3 row A2; test calls like `score(..., today=TEST_DATE)` in `Week1_Scenario6/tests/test_scorer.py`.
- **Category:** 1 — Spec Ambiguity
- **Root cause:** The spec referenced a time anchor (“today”) without saying what the public API is or how to inject a fixed date for tests.
- **Fix location:** `build-loop/iteration-1/prompt.md` (§2.4) + `scope_fit_scorer/scorer.py`

## Gap 3 — `confidence` semantics: §5 step 7 vs the original §6.2 (pure-math) story

- **What was asked (intent):** S2 is a “clear fail” for an off-topic pure-math abstract, which reads like “we should be confident it’s a bad fit”.
- **What the algorithm actually defines:** In §5 step 7, `LOW` is triggered when retrieval is weak (`max top-K sim < 0.30`) — i.e. **retrieval plausibility**, not human editorial obviousness. A pure-math abstract can still be “clearly wrong” to an editor while looking **random/weak** to a statistics-corpus retriever, producing `LOW` confidence.
- **Evidence:** `scope_fit_scorer/scorer.py` confidence block under “Step 7 – confidence” (uses `max_sim` thresholding); the tension is written up as `output.md` §3 row A3.
- **Category:** 1 — Spec Ambiguity (mixed metaphors: “obvious out-of-domain” vs “retrieval gating”)
- **Root cause:** The spec mixed two different meanings of “confidence” without stating precedence or separating fields.
- **Fix location:** `build-loop/iteration-1/prompt.md` (§6.2 + a clarifying note under S2)

## Gap 4 — S2 test expectation did not match §5 step 7 (Category 3 symptoms)

- **What was asked:** executable acceptance tests should reflect the same confidence policy as the algorithm in §5.
- **What happened:** the original S2 acceptance text implied `MEDIUM`/`HIGH`, but for `all-MiniLM-L6-v2` the measured similarities vs a statistics corpus can be extremely low, forcing `LOW` per §5 step 7.
- **Evidence:** The corrected assertion + rationale comment in `Week1_Scenario6/tests/test_scorer.py` (`TestS2ClearFail.test_confidence_is_low`, lines 206–212 in the current file), and the narrative in `output.md` §2/§3 (A3).
- **Category:** 3 — Test Problem (mismatch between acceptance and stated algorithm; fixed by changing the test expectation, not by weakening the 0.30 rule)
- **Root cause:** acceptance expectations drifted from the defined confidence function.
- **Fix location:** `Week1_Scenario6/tests/test_scorer.py` (S2) + aligning text in `build-loop/iteration-1/prompt.md` §6.2

## Summary

| Category | Count |
|---|---|
| 1 — Spec Ambiguity | 3 |
| 2 — Builder Misread | 0 |
| 3 — Test Problem | 1 |
| 4 — Design Gap | 0 |

The category distribution is itself a finding: heavy **Category 1** means the standalone prompt needed more precision; a non-zero **Category 3** means acceptance tests can diverge from the written algorithm and should be re-checked any time the confidence contract changes.
