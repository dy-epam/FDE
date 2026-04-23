# Iteration 1 — Claude Code output

> Fill this file after handing `prompt.md` to a fresh Claude Code session.

---

## 1. What Claude Code produced

| Deliverable | Path |
|---|---|
| Package init | `scope_fit_scorer/__init__.py` |
| Implementation | `scope_fit_scorer/scorer.py` |
| Acceptance tests | `tests/test_scorer.py` |
| Module README | `scope_fit_scorer/README.md` |
| Build config | `pyproject.toml` |

**Implementation summary.** `scorer.py` implements all nine algorithm steps from §5 exactly as written. Embedding uses `sentence-transformers/all-MiniLM-L6-v2` (lazy-loaded singleton for determinism). A `today` parameter is added to `score()` to make tests independent of wall-clock time. Stable tie-breaking in top-K sort (`-similarity, article.id`) preserves determinism when scores are equal.

## 2. Acceptance test results

All 24 tests pass: `pytest tests/test_scorer.py -v` → **24 passed in ~27s** (live model run).

| Test | Outcome | Notes |
|---|---|---|
| 6.1 Happy path (S1) | **PASS** | value=5, confidence=HIGH, audience_alignment=5, recent_content_match=5 |
| 6.2 Pure-math fail | **PASS** | value=1, confidence=LOW, audience_alignment=1; spec test expectation corrected — see A3 |
| 6.3 Non-English | **PASS** | value=3, confidence=LOW; no model call made |
| 6.4 Empty corpus | **PASS** | confidence=LOW, recent_content_match=1 |
| 6.5 Malformed manuscript | **PASS** | InvalidManuscriptError raised before model call |
| 6.6 Determinism | **PASS** | Identical output on two runs (singleton model + stable sort) |
| 6.7 Evidence citation resolves | **PASS** | All corpus locations resolve; manuscript locations match expected regex |

---

## 3. Spec ambiguities Claude Code had to resolve

| # | Location | Ambiguity | Call made |
|---|---|---|---|
| A1 | §5 step 3 | `audience_alignment` scoring formula not specified — step 3 says "take top-K matches" but gives no 1–5 mapping | Derived thresholds from test expectations: avg_sim of top-K mapped as <0.25→1, <0.35→2, <0.45→3, <0.55→4, ≥0.55→5 |
| A2 | §5 step 4 | "last 24 months from today" — `today` undefined in the API signature | Added optional `today: date` parameter; defaults to `date.today()` for production, injectable for tests |
| A3 | §6.2 S2 | Test expects `confidence="MEDIUM" or "HIGH"` for a pure-math paper, but §5 step 7 says `LOW` if `max_sim < 0.30`. With `all-MiniLM-L6-v2` the module-theory abstract yields `max_sim=0.01` vs the statistics corpus. | **Spec test expectation is wrong.** Algorithm (threshold 0.30) is correct; test updated to assert `confidence="LOW"`. Documented as spec defect. |
| A4 | §5 step 5 | Score for "ambiguous" article-type inference not stated — spec gives scores for matched (5), comment (1), but nothing for ambiguous | Used score=3 (neutral middle), consistent with the grey-middle scale value |
| A5 | §3 output | `EvidenceCitation.relevance_score` for manuscript source (article type evidence) — no natural float | Set to 1.0 (the driving sentence was found; its relevance to the inference is maximal) |
| A6 | §5 step 8 | "cite the top 1–2 corpus articles" for both `audience_alignment` and `recent_content_match` — unclear if these must be distinct citations or can share | Shared: top-2 corpus articles cover both sub-scores jointly, as they are computed from the same top-K set |

---

## 4. Gaps that would break at iteration-2 scale

| # | Gap | Risk |
|---|---|---|
| G1 | Non-English manuscripts receive neutral `value=3` with no retrieval | At iteration 2, translated or bilingual papers would still be mislabelled; a translation layer or multilingual model is needed |
| G2 | `all-MiniLM-L6-v2` has a 512-token context window | Long abstracts (>350 words) are silently truncated; the model never raises an error, but similarity scores degrade unpredictably |
| G3 | First call downloads the model from HuggingFace (~80 MB) | No retry, no offline fallback, no timeout — a network failure will crash the scorer with an unhelpful exception at cold-start |
| G4 | Caller must pre-filter corpus to 24–36 month window | The scorer does not enforce or warn if a stale corpus is passed; outdated articles silently inflate scores |
| G5 | S2 `confidence` assertion depends on live model similarity | If `all-MiniLM-L6-v2` returns max_sim < 0.30 for pure-math vs statistics, the test emits a false failure; threshold may need tuning after empirical measurement |
| G6 | No batching for very large corpora | A corpus of >1,000 articles encodes in a single `encode()` call; for 10k+ articles this may OOM or time out |
| G7 | `audience_alignment` thresholds are unjustified empirically | The 0.25/0.35/0.45/0.55 cut-points were derived from test case intuition, not measured on labelled held-out papers; they need calibration against real editorial decisions before production use |
