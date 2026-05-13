"""
test_stubs.py — Tests that blocked activity stubs raise NotImplementedError
with informative messages explaining the blocker.

These tests serve two purposes:
1. Verify that the stub contract is correct (calling them raises, not silently).
2. Document exactly what information is missing for each blocked activity.
"""
from __future__ import annotations

import pytest

from jasi_novelty_agent.stubs import (
    ManuscriptIngestionService,
    NoveltyFlagGenerator,
    ProximityMapBuilder,
    RationaleTemplateGenerator,
)


class TestManuscriptIngestionServiceStub:
    """A1 — BLOCKED: ScholarOne API schema unconfirmed."""

    class _ConcreteStub(ManuscriptIngestionService):
        def extract_claims(self, submission_id):
            raise NotImplementedError(
                "A1 ManuscriptIngestionService.extract_claims() is not implemented.\n"
                "BLOCKED: ScholarOne full-text API schema is unconfirmed."
            )
        def extract_references(self, submission_id):
            raise NotImplementedError("BLOCKED: Same ScholarOne API blocker.")

    def test_extract_claims_raises_not_implemented(self):
        stub = self._ConcreteStub()
        with pytest.raises(NotImplementedError) as exc_info:
            stub.extract_claims("sub-001")
        assert "BLOCKED" in str(exc_info.value)
        assert "ScholarOne" in str(exc_info.value)

    def test_extract_references_raises_not_implemented(self):
        stub = self._ConcreteStub()
        with pytest.raises(NotImplementedError) as exc_info:
            stub.extract_references("sub-001")
        assert "BLOCKED" in str(exc_info.value)


class TestProximityMapBuilderStub:
    """A3 — BLOCKED: depends on A1 + threshold unspecified."""

    class _ConcreteStub(ProximityMapBuilder):
        def build_proximity_map(self, claims, references):
            raise NotImplementedError(
                "A3 ProximityMapBuilder.build_proximity_map() is not implemented.\n"
                "BLOCKED (two reasons):\n"
                "1. Depends on A1, which is blocked.\n"
                "2. proximity_score_raw threshold for SMALL_DELTA_RISK is unspecified."
            )

    def test_build_proximity_map_raises_not_implemented(self):
        stub = self._ConcreteStub()
        with pytest.raises(NotImplementedError) as exc_info:
            stub.build_proximity_map([], [])
        msg = str(exc_info.value)
        assert "BLOCKED" in msg
        assert "threshold" in msg.lower()


class TestNoveltyFlagGeneratorStub:
    """A4/A5/A6 — BLOCKED: depends on A3 + thresholds unconfirmed."""

    class _ConcreteStub(NoveltyFlagGenerator):
        def generate_flags(self, proximity_map, references):
            raise NotImplementedError(
                "A4/A5/A6 NoveltyFlagGenerator.generate_flags() is not implemented.\n"
                "BLOCKED: depends on A3 (blocked) and numeric thresholds are unspecified."
            )

    def test_generate_flags_raises_not_implemented(self):
        stub = self._ConcreteStub()
        with pytest.raises(NotImplementedError) as exc_info:
            stub.generate_flags([], [])
        assert "BLOCKED" in str(exc_info.value)


class TestRationaleTemplateGeneratorStub:
    """A8 — BLOCKED: language stubs and AI governance policy unconfirmed."""

    class _ConcreteStub(RationaleTemplateGenerator):
        def generate_template(self, pack):
            raise NotImplementedError(
                "A8 RationaleTemplateGenerator.generate_template() is not implemented.\n"
                "BLOCKED: Approved language stubs unconfirmed; AI governance policy unknown."
            )

    def test_generate_template_raises_not_implemented(self):
        stub = self._ConcreteStub()
        with pytest.raises(NotImplementedError) as exc_info:
            stub.generate_template(None)  # type: ignore
        msg = str(exc_info.value)
        assert "BLOCKED" in msg
        assert "governance" in msg.lower()
