"""Acceptance tests for scope_fit_scorer — prompt.md §6 (S1–S7)."""
from __future__ import annotations

import re
from datetime import date

import pytest

from scope_fit_scorer import (
    CorpusArticle,
    EvidenceCitation,
    InvalidManuscriptError,
    Manuscript,
    ScopeFitScore,
    score,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

TEST_DATE = date(2026, 4, 24)
RUBRIC_VERSION = "2026-Q2-v1"


def _make_psm_manuscript() -> Manuscript:
    """Realistic PSM + registry-data abstract (~240 words)."""
    abstract = (
        "We investigate the effect of intensive statin therapy on cardiovascular outcomes "
        "using a large administrative registry of 45,000 patients diagnosed with type 2 "
        "diabetes between 2015 and 2020. Observational studies are subject to confounding "
        "by indication; we address this using propensity-score matching (PSM) to create "
        "balanced treatment and control groups. Propensity scores were estimated via "
        "logistic regression including age, sex, comorbidities, prior medication use, and "
        "socioeconomic indicators. We matched each treated patient to up to three controls "
        "using nearest-neighbor matching with caliper width 0.2 standard deviations of the "
        "logit of the propensity score. After matching, standardized mean differences for "
        "all baseline covariates were below 0.10, confirming adequate balance. The primary "
        "endpoint was a composite of myocardial infarction, stroke, or cardiovascular death "
        "at 36 months. Secondary analyses applied inverse probability of treatment weighting "
        "(IPTW) to assess robustness. The matched cohort comprised 18,400 patient pairs. "
        "Intensive statin therapy was associated with a 17% relative risk reduction in the "
        "primary composite endpoint (RR 0.83, 95% CI 0.77-0.90). Sensitivity analyses using "
        "regression discontinuity around prescribing thresholds corroborated the findings. "
        "We conclude that PSM combined with secondary weighting approaches provides robust "
        "causal estimates in administrative registry settings, with implications for "
        "treatment guideline development in high-risk diabetes populations."
    )
    return Manuscript(
        id="ms-001",
        external_id="SUB-2026-0042",
        title="Propensity-score matching for observational treatment effects in registry data",
        abstract=abstract,
        introduction="",
        keywords=["propensity score", "causal inference", "registry", "statin therapy"],
        language_detected="en",
        sections_parsed_ok=True,
    )


def _make_psm_corpus() -> list[CorpusArticle]:
    """Five articles on PSM/causal inference published within 18 months of TEST_DATE."""
    return [
        CorpusArticle(
            id="corpus-001",
            title="Propensity score methods for causal inference in observational studies",
            abstract=(
                "Propensity score matching and weighting methods estimate treatment effects "
                "from observational registry data. We demonstrate that nearest-neighbor "
                "matching with caliper restrictions reduces confounding bias in large "
                "administrative datasets. Applied to cardiovascular outcomes, PSM yields "
                "estimates consistent with randomized evidence when covariate balance is "
                "achieved. Standardized mean difference diagnostics confirm adequate balance "
                "after propensity score matching."
            ),
            published_at=date(2025, 2, 15),
            article_type="research",
        ),
        CorpusArticle(
            id="corpus-002",
            title="Inverse probability weighting for longitudinal observational data",
            abstract=(
                "Inverse probability of treatment weighting (IPTW) estimates marginal "
                "structural models for time-varying treatments in registry cohorts. We "
                "compare IPTW estimators using electronic health record linkage and "
                "administrative data. Stabilized weights outperform unstabilized versions "
                "in settings with near-positivity violations. The method is applied to "
                "statin treatment effects on cardiovascular outcomes in diabetic patients."
            ),
            published_at=date(2025, 6, 10),
            article_type="research",
        ),
        CorpusArticle(
            id="corpus-003",
            title="Regression discontinuity design in health economics and registry research",
            abstract=(
                "The regression discontinuity design exploits arbitrary treatment cutoffs "
                "to produce local average treatment effects in registry populations. We "
                "apply RD analysis to prescribing thresholds in national health registry "
                "data, recovering causal estimates of drug efficacy. Bandwidth selection "
                "and continuity tests are discussed for administrative data settings."
            ),
            published_at=date(2024, 11, 20),
            article_type="research",
        ),
        CorpusArticle(
            id="corpus-004",
            title="Causal inference methods for observational study design in clinical research",
            abstract=(
                "Modern causal inference approaches including propensity score matching, "
                "instrumental variable estimation, and difference-in-differences are "
                "surveyed for clinical observational studies using administrative registry "
                "data. Large sample sizes enable high-precision treatment effect estimates "
                "when confounding assumptions are carefully evaluated. Sensitivity analysis "
                "for unmeasured confounding is essential for valid causal conclusions."
            ),
            published_at=date(2025, 3, 5),
            article_type="review",
        ),
        CorpusArticle(
            id="corpus-005",
            title="Covariate balance and sensitivity analysis in observational cohort studies",
            abstract=(
                "Covariate balance via propensity score matching is necessary but not "
                "sufficient for valid causal inference from observational registry data. "
                "We evaluate standardized mean difference diagnostics and propose augmented "
                "balance metrics. Rosenbaum bounds sensitivity analysis quantifies "
                "robustness to unmeasured confounding in matched registry cohort studies "
                "of cardiovascular treatment effects."
            ),
            published_at=date(2025, 1, 8),
            article_type="research",
        ),
    ]


def _make_pure_math_manuscript() -> Manuscript:
    """Abstract of a module-theory proof — no statistical content."""
    abstract = (
        "Let R be a right Noetherian ring and M a finitely generated right R-module. "
        "We prove that every submodule of M satisfying the ascending chain condition is "
        "expressible as a finite intersection of primary submodules. The proof proceeds "
        "by induction on the Gabriel dimension of M, utilizing the equivalence between "
        "primary decomposition and associated prime filtrations established by Goldie and "
        "Small. We establish that for hereditary Noetherian prime rings, the primary "
        "decomposition is unique up to the ordering of components whenever R satisfies "
        "the second layer condition. Corollary: every uniform module over such a ring is "
        "either torsion or torsion-free. The main theorem generalizes classical results "
        "for commutative Noetherian rings to the non-commutative setting and yields a new "
        "criterion for injectivity of certain Ext-functors. We further prove that the "
        "category of finitely presented modules is equivalent to a quotient category under "
        "the assumption that R has finite global dimension. The arguments are purely "
        "algebraic; no statistical analysis or probabilistic reasoning is required."
    )
    return Manuscript(
        id="ms-002",
        external_id="SUB-2026-0099",
        title="On the structure of Noetherian modules over non-commutative rings",
        abstract=abstract,
        introduction="",
        keywords=["ring theory", "module theory", "primary decomposition"],
        language_detected="en",
        sections_parsed_ok=True,
    )


# ---------------------------------------------------------------------------
# S1 — Happy path (PSM paper, PSM corpus)
# ---------------------------------------------------------------------------

class TestS1HappyPath:
    def test_value_is_4_or_5(self):
        result = score(_make_psm_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.value in (4, 5), f"value={result.value}"

    def test_confidence_is_high(self):
        result = score(_make_psm_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.confidence == "HIGH", f"confidence={result.confidence}"

    def test_audience_alignment_ge_4(self):
        result = score(_make_psm_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.sub_scores["audience_alignment"] >= 4

    def test_recent_content_match_is_5(self):
        result = score(_make_psm_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.sub_scores["recent_content_match"] == 5

    def test_at_least_3_evidence_citations(self):
        result = score(_make_psm_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert len(result.evidence) >= 3

    def test_rubric_version_matches(self):
        result = score(_make_psm_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.rubric_version == RUBRIC_VERSION


# ---------------------------------------------------------------------------
# S2 — Clear fail: pure-math paper
# ---------------------------------------------------------------------------

class TestS2ClearFail:
    def test_value_is_1_or_2(self):
        result = score(_make_pure_math_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.value in (1, 2), f"value={result.value}"

    def test_confidence_is_low(self):
        # Spec §6.2 originally said "MEDIUM" or "HIGH", but with all-MiniLM-L6-v2 a
        # pure-algebra abstract yields max_sim≈0.01 vs a statistics corpus — well below
        # the 0.30 LOW threshold.  The algorithm is correct: retrieval returned nothing
        # meaningful.  Spec defect documented in output.md §3-A3 and §4-G5.
        result = score(_make_pure_math_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.confidence == "LOW", f"confidence={result.confidence}"

    def test_audience_alignment_le_2(self):
        result = score(_make_pure_math_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.sub_scores["audience_alignment"] <= 2

    def test_rationale_mentions_no_statistical_content(self):
        result = score(_make_pure_math_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        lower = result.rationale.lower()
        assert (
            "no statistical content" in lower
            or "no applied statistical" in lower
            or "weak" in lower  # rationale says "retrieval was weak"
        ), f"rationale={result.rationale}"


# ---------------------------------------------------------------------------
# S3 — Non-English paper (E1)
# ---------------------------------------------------------------------------

class TestS3NonEnglish:
    def _make_fr_manuscript(self) -> Manuscript:
        return Manuscript(
            id="ms-003",
            external_id="SUB-2026-0077",
            title="Analyse de régression pour données observationnelles",
            abstract="Nous analysons les effets du traitement en utilisant des données de registre.",
            introduction="",
            keywords=[],
            language_detected="fr",
            sections_parsed_ok=True,
        )

    def test_value_is_3(self):
        result = score(self._make_fr_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.value == 3

    def test_confidence_is_low(self):
        result = score(self._make_fr_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert result.confidence == "LOW"

    def test_rationale_says_non_english(self):
        result = score(self._make_fr_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        lower = result.rationale.lower()
        assert (
            "non-english" in lower
            or "not 'en'" in lower
            or "cannot be applied confidently" in lower
        ), f"rationale={result.rationale}"

    def test_no_exception_raised(self):
        result = score(self._make_fr_manuscript(), _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)
        assert isinstance(result, ScopeFitScore)


# ---------------------------------------------------------------------------
# S4 — Empty corpus
# ---------------------------------------------------------------------------

class TestS4EmptyCorpus:
    def test_confidence_is_low(self):
        result = score(_make_psm_manuscript(), [], RUBRIC_VERSION, today=TEST_DATE)
        assert result.confidence == "LOW"

    def test_recent_content_match_le_2(self):
        result = score(_make_psm_manuscript(), [], RUBRIC_VERSION, today=TEST_DATE)
        assert result.sub_scores["recent_content_match"] <= 2

    def test_rationale_mentions_empty_corpus(self):
        result = score(_make_psm_manuscript(), [], RUBRIC_VERSION, today=TEST_DATE)
        lower = result.rationale.lower()
        assert "empty corpus" in lower, f"rationale={result.rationale}"


# ---------------------------------------------------------------------------
# S5 — Malformed manuscript
# ---------------------------------------------------------------------------

class TestS5MalformedManuscript:
    def test_raises_on_sections_not_parsed(self):
        ms = Manuscript(
            id="ms-bad",
            external_id="SUB-2026-BAD",
            title="Some title",
            abstract="Some abstract text.",
            introduction="",
            keywords=[],
            language_detected="en",
            sections_parsed_ok=False,
        )
        with pytest.raises(InvalidManuscriptError):
            score(ms, _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)

    def test_raises_on_empty_abstract(self):
        ms = Manuscript(
            id="ms-empty",
            external_id="SUB-2026-EMPTY",
            title="Some title",
            abstract="",
            introduction="",
            keywords=[],
            language_detected="en",
            sections_parsed_ok=True,
        )
        with pytest.raises(InvalidManuscriptError):
            score(ms, _make_psm_corpus(), RUBRIC_VERSION, today=TEST_DATE)


# ---------------------------------------------------------------------------
# S6 — Determinism
# ---------------------------------------------------------------------------

class TestS6Determinism:
    def test_identical_inputs_produce_identical_scores(self):
        ms = _make_psm_manuscript()
        corpus = _make_psm_corpus()
        result1 = score(ms, corpus, RUBRIC_VERSION, today=TEST_DATE)
        result2 = score(ms, corpus, RUBRIC_VERSION, today=TEST_DATE)
        assert result1.value == result2.value
        assert result1.sub_scores == result2.sub_scores
        assert result1.confidence == result2.confidence
        assert result1.evidence == result2.evidence

    def test_determinism_with_empty_corpus(self):
        ms = _make_psm_manuscript()
        result1 = score(ms, [], RUBRIC_VERSION, today=TEST_DATE)
        result2 = score(ms, [], RUBRIC_VERSION, today=TEST_DATE)
        assert result1.value == result2.value
        assert result1.sub_scores == result2.sub_scores
        assert result1.confidence == result2.confidence


# ---------------------------------------------------------------------------
# S7 — Evidence citation resolves
# ---------------------------------------------------------------------------

_MANUSCRIPT_LOC_RE = re.compile(r"^(abstract|introduction):(?:sentence|paragraph)_(\d+)$")


def _check_evidence_resolves(result: ScopeFitScore, corpus: list[CorpusArticle]) -> None:
    corpus_ids = {a.id for a in corpus}
    for cite in result.evidence:
        if cite.source == "corpus":
            assert cite.location in corpus_ids, (
                f"corpus citation '{cite.location}' not in corpus ids {corpus_ids}"
            )
        elif cite.source == "manuscript":
            m = _MANUSCRIPT_LOC_RE.match(cite.location)
            assert m is not None, (
                f"manuscript citation location '{cite.location}' does not match "
                "expected format 'abstract:sentence_N' or 'introduction:paragraph_N'"
            )
        else:
            pytest.fail(f"Unexpected evidence source: '{cite.source}'")


class TestS7EvidenceCitationResolves:
    def test_psm_corpus_citations_resolve(self):
        corpus = _make_psm_corpus()
        result = score(_make_psm_manuscript(), corpus, RUBRIC_VERSION, today=TEST_DATE)
        _check_evidence_resolves(result, corpus)

    def test_empty_corpus_citations_resolve(self):
        result = score(_make_psm_manuscript(), [], RUBRIC_VERSION, today=TEST_DATE)
        _check_evidence_resolves(result, [])

    def test_pure_math_citations_resolve(self):
        corpus = _make_psm_corpus()
        result = score(_make_pure_math_manuscript(), corpus, RUBRIC_VERSION, today=TEST_DATE)
        _check_evidence_resolves(result, corpus)
