"""
stubs.py — Protocol stubs for BLOCKED activities.

Each stub raises NotImplementedError with a precise explanation of:
  - What the activity does
  - Why it is blocked
  - What information is needed to unblock it

Blocked activities per APD §8:
  A1  — ScholarOne full-text API schema unconfirmed
  A3  — Depends on A1 + proximity_score_raw threshold unspecified
  A4  — Depends on A3 + no confirmed threshold for flag triggers
  A5  — Sub-trigger of A4 (same blocker)
  A6  — Sub-trigger of A4 (same blocker)
  A8  — Approved language stubs require confirmed policy; AI governance unknown
"""
from __future__ import annotations

from typing import Protocol, runtime_checkable

from .models import (
    Claim,
    EvidencePack,
    ProximityEntry,
    RationaleTemplate,
    Reference,
    SignalFlag,
)


# ---------------------------------------------------------------------------
# A1 — Ingest manuscript and extract structured contribution claims
# ---------------------------------------------------------------------------

@runtime_checkable
class ManuscriptIngestionService(Protocol):
    """
    A1: Ingest manuscript and extract structured contribution claims.

    Autonomy level: Acts + Human Notified (APD §5 A1).
    Trigger: Submission enters S3 queue in ScholarOne (workflow state change event).
    Input: ScholarOne manuscript record (PDF/XML full text via API).
    Output: list[Claim]  — {claim_id, claim_text, claim_section, confidence_of_extraction}

    BLOCKED — two separate blockers:
    (1) ScholarOne full-text access method is unconfirmed (REST API? SFTP dump?).
    (2) ScholarOne API field schema for manuscript full-text is unconfirmed.
        The APD states 'ScholarOne full-text access and API field schema
        unconfirmed' (§8 Blocked pending clarification).

    Required to unblock:
    - Confirmed ScholarOne API endpoint for full-text retrieval.
    - Field schema: which API response fields contain abstract vs. introduction
      vs. body text.
    - Authentication mechanism (API key? OAuth? IP allowlist?).
    - Whether PDF or XML is the primary format (XML preferred for structured
      section extraction without layout heuristics).
    """

    def extract_claims(self, submission_id: str) -> list[Claim]:
        raise NotImplementedError(
            "A1 ManuscriptIngestionService.extract_claims() is not implemented.\n"
            "BLOCKED: ScholarOne full-text API schema is unconfirmed.\n"
            "Required: confirmed ScholarOne API endpoint, field schema for "
            "abstract/introduction sections, and authentication mechanism."
        )

    def extract_references(self, submission_id: str) -> list[Reference]:
        """
        Extract raw reference list from manuscript (input to A2).

        Also blocked for the same reason as extract_claims.
        """
        raise NotImplementedError(
            "A1 ManuscriptIngestionService.extract_references() is not implemented.\n"
            "BLOCKED: Same ScholarOne API blocker as extract_claims().\n"
            "The reference list format (plain text, XML, structured DOI list) "
            "is also unspecified."
        )


# ---------------------------------------------------------------------------
# A3 — Build prior-work proximity map
# ---------------------------------------------------------------------------

@runtime_checkable
class ProximityMapBuilder(Protocol):
    """
    A3: Build prior-work proximity map (claim-to-reference linkage).

    Autonomy level: Acts + Human Notified (APD §5 A3).
    Trigger: A2 completes successfully.
    Input: Claim list (A1); enriched reference list (A2).
    Output: list[ProximityEntry]

    BLOCKED — two blockers:
    (1) Depends on A1 completing (which is itself blocked — see ManuscriptIngestionService).
    (2) The proximity_score_raw threshold that triggers A5 (SMALL_DELTA_RISK) is
        not specified anywhere in the APD.  §3 A5 says 'proximity_score_raw exceeds
        a deterministic threshold' but gives no numeric value, no normalisation
        range, and no description of the scoring algorithm.

    Required to unblock:
    - A1 must be unblocked and delivering Claim objects.
    - The proximity scoring algorithm must be specified (embedding cosine
      similarity? keyword overlap? citation graph distance?).
    - The numeric threshold for SMALL_DELTA_RISK must be confirmed by the
      editorial team and recorded in policy (to support F3 monitoring).
    """

    def build_proximity_map(
        self,
        claims: list[Claim],
        references: list[Reference],
    ) -> list[ProximityEntry]:
        raise NotImplementedError(
            "A3 ProximityMapBuilder.build_proximity_map() is not implemented.\n"
            "BLOCKED (two reasons):\n"
            "1. Depends on A1, which is blocked (ScholarOne API schema unconfirmed).\n"
            "2. proximity_score_raw threshold for SMALL_DELTA_RISK trigger is not "
            "specified in the APD.  No scoring algorithm or numeric value provided."
        )


# ---------------------------------------------------------------------------
# A4 / A5 / A6 — Novelty signal flag generation
# ---------------------------------------------------------------------------

@runtime_checkable
class NoveltyFlagGenerator(Protocol):
    """
    A4/A5/A6: Generate novelty signal summary and deterministic pattern flags.

    Autonomy level: Proposes + Human Approves (APD §5 A4, A5, A6).
    Trigger: A3 completes.
    Input: Proximity map (A3); venue metadata from A2.
    Output: list[SignalFlag]

    BLOCKED — two blockers:
    (1) Depends on A3, which depends on A1 (both blocked — see above).
    (2) The APD does not specify:
        - The numeric threshold for proximity_score_raw that triggers SMALL_DELTA_RISK (A5).
        - What 'high' claim overlap means for OPTICS_RISK_VENUE (A6) — no threshold given.
        - Whether RESTATEMENT_RISK and SELF_CITATION_OVERLAP have distinct thresholds
          or are triggered by the same proximity_score_raw value.
        The APD §8 notes: 'Approved novelty threshold language not confirmed.'

    Required to unblock:
    - A3 must be unblocked.
    - Numeric thresholds for all flag types must be confirmed by editorial team.
    - 'Same venue/year' definition for OPTICS_RISK_VENUE must be specified
      (same ISSN? same short name? same publisher? tolerance window for year?).
    """

    def generate_flags(
        self,
        proximity_map: list[ProximityEntry],
        references: list[Reference],
    ) -> list[SignalFlag]:
        raise NotImplementedError(
            "A4/A5/A6 NoveltyFlagGenerator.generate_flags() is not implemented.\n"
            "BLOCKED (two reasons):\n"
            "1. Depends on A3 (and transitively A1), both blocked.\n"
            "2. Numeric thresholds for flag triggers are unspecified in the APD.\n"
            "   APD §8 confirms: 'Approved novelty threshold language not confirmed.'"
        )


# ---------------------------------------------------------------------------
# A8 — Generate draft rationale template
# ---------------------------------------------------------------------------

@runtime_checkable
class RationaleTemplateGenerator(Protocol):
    """
    A8: Generate draft rationale template for AE/EiC completion.

    Autonomy level: Proposes + Human Approves (APD §5 A8).
    Trigger: A7 complete.
    Input: Evidence pack (A7); submission metadata.
    Output: RationaleTemplate with blank fields for human completion.

    BLOCKED — two blockers:
    (1) Language stubs for common patterns (small-delta, restatement, genuine
        contribution) require confirmed editorial policy.  The APD states
        'Approved language stubs require confirmed policy' (§8).
    (2) AI governance policy for this journal is unknown.  The APD explicitly
        notes 'AI governance policy unknown' (§8), which means it is unclear
        whether any AI-generated draft text is permitted in the rationale
        template, even as stub language.  If AI-generated text is prohibited,
        the stubs must be written entirely by a human editor.

    Required to unblock:
    - Editorial team must provide approved language stubs for each pattern.
    - AI governance policy must be confirmed: is any AI-drafted stub text
      permitted in the rationale template, given Failure Mode F4 risks?
    - The 'borderline-reject language' rewrite trigger (E5) scope must be
      clarified: which specific phrases require EiC review?
    """

    def generate_template(self, pack: EvidencePack) -> RationaleTemplate:
        raise NotImplementedError(
            "A8 RationaleTemplateGenerator.generate_template() is not implemented.\n"
            "BLOCKED (two reasons):\n"
            "1. Approved language stubs for rationale patterns are unconfirmed "
            "(APD §8: 'Approved language stubs require confirmed policy').\n"
            "2. AI governance policy is unknown — it is unclear whether any "
            "AI-drafted text is permitted in the rationale template at all "
            "(APD §8: 'AI governance policy unknown'). "
            "If prohibited, stubs must come entirely from a human editor."
        )
