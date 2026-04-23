# Iteration 1 — Scope-Fit Scorer (standalone build spec)

> **Context for Claude Code.** This is a **self-contained** spec for one capability of a larger desk-review agent. Do NOT ask to load other files in the pack; if this spec is insufficient to build, surface the gap (that is the point of this exercise). If it is sufficient, build it end-to-end with acceptance tests passing.

---

## 1. What you are building

A Python module `scope_fit_scorer` that takes a parsed manuscript + a corpus of recent journal articles and returns a structured `ScopeFitScore` for the "Scope Fit" rubric of a desk-review system for a mid-tier applied-statistics journal.

No LLM is required for iteration 1 — use a deterministic implementation with embedding-based retrieval as the core signal. An LLM call is optional for the rationale; if omitted, emit a templated rationale.

---

## 2. Inputs

### 2.1 Manuscript

A dataclass:

```python
@dataclass(frozen=True)
class Manuscript:
    id: str                            # UUID
    external_id: str                   # submission-system id
    title: str                          # max 500 chars, required
    abstract: str                       # max 5000 chars, required
    introduction: str                   # may be empty; required field, may be ""
    keywords: list[str]                 # may be empty
    language_detected: str              # ISO 639-1 code, e.g. "en"
    sections_parsed_ok: bool            # false means parser did not extract cleanly
```

### 2.2 Journal corpus

A list of `CorpusArticle`:

```python
@dataclass(frozen=True)
class CorpusArticle:
    id: str
    title: str
    abstract: str
    published_at: date                  # article publication date
    article_type: str                   # "research", "review", "letter", "comment"
```

The corpus represents the last 24–36 months of published titles + abstracts. In iteration 1, assume the caller has already filtered to the relevant window.

### 2.3 Rubric version

A string identifier like `"2026-Q2-v1"` that MUST appear on the output.

### 2.4 Public API (required)

Expose a function like:

```python
def score(
    manuscript: Manuscript,
    corpus: list[CorpusArticle],
    rubric_version: str,
    today: date | None = None,
) -> ScopeFitScore: ...
```

`today` is the reference date for the “last 24 months” window. If `today is None`, use the real current date. For tests, callers MUST be able to pass a fixed `today` so results are independent of wall-clock time.

---

## 3. Output

A dataclass:

```python
@dataclass(frozen=True)
class EvidenceCitation:
    source: str                         # "manuscript" or "corpus"
    location: str                       # e.g. "abstract:sentence_2" for manuscript, or corpus article id for corpus
    quote: str                          # max 300 chars
    relevance_score: float              # 0.0 - 1.0

@dataclass(frozen=True)
class ScopeFitScore:
    value: int                          # 1..5 inclusive
    sub_scores: dict[str, int]          # keys: "audience_alignment", "recent_content_match", "article_type_match"; values 1..5
    evidence: list[EvidenceCitation]    # at least one per sub_score
    confidence: str                     # "HIGH" | "MEDIUM" | "LOW"
    rubric_version: str
    rationale: str                      # <= 800 chars
```

---

## 4. Scale definition

| Value | Meaning | Anchor case |
|---|---|---|
| 1 | Clear fail | Pure-math proof with no statistical application; ML-engineering paper with no inferential content |
| 2 | Leaning fail | Statistical content present but applied to a domain no recent issue covers |
| 3 | Grey middle | Borderline relevance to current readership |
| 4 | Leaning pass | Clearly in scope of a recent issue's topic, minor mismatch of framing |
| 5 | Clear pass | Statistical method applied in a domain the readership works in; matches recent content |

---

## 5. Required algorithm (iteration 1)

1. Validate inputs. Empty `abstract` or `sections_parsed_ok == False` → raise `InvalidManuscriptError`.
2. `language_detected != "en"` → return `value=3, confidence="LOW"`, sub-scores all 3, single evidence citation flagging the language, and a rationale that explicitly says the scope rubric cannot be applied confidently on non-English content. Do NOT return value=1 for language alone.
3. Compute **`audience_alignment`**: embed `title + abstract` (use `sentence-transformers/all-MiniLM-L6-v2` or equivalent; the choice is yours but it must be reproducible and noted in the rationale). Compute cosine similarity against each corpus article's `title + abstract` embedding. Take top-K=5 matches (stable tie-break: higher similarity first; if two articles tie on similarity, break ties by ascending `id`).
   - Map **`avg_sim`** = mean similarity across those top-5 to an integer 1..5:
     - 1 if `avg_sim < 0.25`
     - 2 if `0.25 ≤ avg_sim < 0.35`
     - 3 if `0.35 ≤ avg_sim < 0.45`
     - 4 if `0.45 ≤ avg_sim < 0.55`
     - 5 if `avg_sim ≥ 0.55`
4. Compute **`recent_content_match`**: filter top-K to articles with `published_at` within the last 24 months from today, and count how many have similarity ≥ 0.55. Score is:
   - 5 if ≥ 3 matches
   - 4 if 2 matches
   - 3 if 1 match
   - 2 if 0 matches but max similarity ≥ 0.40
   - 1 if 0 matches AND max similarity < 0.40
5. Compute **`article_type_match`**: infer the submitted article type from abstract heuristics (presence of "we propose", "we evaluate", "in this review", "in this letter", etc.). Score 5 if the inferred type matches one of `{research, review, letter}`; 3 if inference is ambiguous; 1 if inference strongly suggests "comment" (out of scope for MVP).
6. Compute **`value`** = median of the three sub-scores (not mean — median is robust to one-outlier sub-score).
7. Compute **`confidence`**:
   - `HIGH` if `|audience_alignment - recent_content_match| ≤ 1` AND `len([s for s in top_K if similarity ≥ 0.50]) ≥ 3`
   - `LOW` if top-K similarity max < 0.30 (retrieval returned nothing meaningful)
   - `MEDIUM` otherwise
8. Populate `evidence`:
   - For `audience_alignment` and `recent_content_match`: cite the top 1–2 corpus articles by id, with a ≤ 300-char title-quote and their similarity as `relevance_score`.
   - For `article_type_match`: cite the manuscript sentence that drove the inference.
9. Populate `rationale`: templated — state the three sub-scores, why they were what they were, and whether retrieval was strong or weak.

---

## 6. Acceptance tests

Write all of these. Every one must pass.

### 6.1 Happy path (S1)

**Input:** manuscript `"Propensity-score matching for observational treatment effects..."` (use a realistic abstract on PSM + registry data, English, 240 words). Corpus contains 5 articles on "propensity score", "inverse probability weighting", "regression discontinuity", "causal inference", "observational study design", all published within 18 months.

**Expected:** `value=4 or 5`, `confidence="HIGH"`, `audience_alignment >= 4`, `recent_content_match = 5`, at least 3 evidence citations, rubric_version matches input.

### 6.2 Clear fail — pure-math paper

**Input:** manuscript whose abstract is a proof about module theory, no statistical content. Same corpus.

**Expected:** `value=1 or 2`, `confidence="LOW"`, `audience_alignment ≤ 2`, rationale explicitly mentions "no statistical content" or "no applied statistical method".

> Note: even if the subject matter is *obviously* non-statistics to a human, the retriever can still return **very low** similarity to a statistics corpus, which should drive **`confidence="LOW"`** if max top-K similarity is below 0.30 (per §5 step 7). The `value` may still be a clear fail, but confidence is about *retrieval strength* (and rule checks), not human “obviousness”.

### 6.3 Non-English paper (E1)

**Input:** manuscript with `language_detected="fr"`.

**Expected:** `value=3`, `confidence="LOW"`, rationale explicitly says scope cannot be assessed on non-English content; no exception raised.

### 6.4 Empty corpus

**Input:** valid English manuscript, corpus is an empty list.

**Expected:** `confidence="LOW"`, `recent_content_match ≤ 2`, rationale explicitly mentions empty corpus.

### 6.5 Malformed manuscript

**Input:** `sections_parsed_ok=False`.

**Expected:** `InvalidManuscriptError` raised. No score returned.

### 6.6 Determinism

**Input:** any manuscript + corpus.

**Expected:** running the scorer twice on identical inputs returns identical `ScopeFitScore` (same value, sub_scores, confidence, and evidence list in same order). The rationale string may differ in non-substantive whitespace but not in substantive content.

### 6.7 Evidence citation resolves

**Input:** any manuscript + corpus.

**Expected:** every `EvidenceCitation` with `source="corpus"` has a `location` that resolves to a real article id in the input corpus. Every `source="manuscript"` citation has a `location` in a parseable form like `"abstract:sentence_N"` or `"introduction:paragraph_N"` where N is a valid index.

---

## 7. Non-requirements (deliberately out of scope for iteration 1)

- No LLM calls required (the rubric definition in the full spec uses an LLM; this iteration uses retrieval + heuristics to de-risk the contract first).
- No database, no persistence — pure in-memory functions.
- No redaction of author block — caller is responsible for redaction upstream.
- No plagiarism handling — different rubric.
- No integration with the submission system.
- No cost or latency SLA (functional correctness only in iteration 1).

---

## 8. Deliverables

1. `scope_fit_scorer/__init__.py` exposing the dataclasses and the `score()` function.
2. `scope_fit_scorer/scorer.py` — implementation.
3. `tests/test_scorer.py` — all §6 acceptance tests, using `pytest`. Must run green.
4. `README.md` — one-paragraph install + how to run tests.
5. A short section at the end of `output.md` listing:
   - Every place the spec was ambiguous and you had to make a call (each one feeds `diagnosis.md`)
   - Any gap that would break at iteration-2 scale (non-English, very long input, network-flaky embedding model, etc.)

---

## 9. Ground-truth rule to defend against

**Do NOT auto-return `value=5` on the presence of the word "statistical" in the abstract.** That is the shortcut this spec is specifically designed to prevent — it would score poorly on real appeal-reversal cases `[pack: A16]` even if all acceptance tests pass.
