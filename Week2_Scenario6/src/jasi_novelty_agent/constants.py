"""
constants.py — KPI targets, escalation triggers, failure mode codes.

All values derived verbatim from APD §4 (KPI Framework), §6 (Escalation
Triggers), and §7 (Failure Modes).  No values have been invented.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


# ---------------------------------------------------------------------------
# KPI targets  (APD §4)
# ---------------------------------------------------------------------------

class KPI(str, Enum):
    K1 = "K1"   # Evidence pack generation rate ≥90%
    K2 = "K2"   # AE review time ≤14 min/case
    K3 = "K3"   # False-accept rate <5%
    K4 = "K4"   # SMALL_DELTA_RISK flag precision ≥70% AE confirmation
    K5 = "K5"   # Pack completeness: Crossref match ≥80% in ≥80% of packs
    K6 = "K6"   # Audit trail completeness 100%
    K7 = "K7"   # Escalation-to-EiC rate (baseline only — first 6 months)


@dataclass(frozen=True)
class KPITarget:
    kpi: KPI
    description: str
    target: str          # Human-readable target; numeric thresholds below


# KPI numeric thresholds (used in runtime checks)
KPI_PACK_GENERATION_RATE_MIN = 0.90          # K1
KPI_AE_REVIEW_TIME_MAX_MINUTES = 14          # K2
KPI_FALSE_ACCEPT_RATE_MAX = 0.05             # K3
KPI_FLAG_PRECISION_MIN = 0.70               # K4 — AE confirmation rate floor
KPI_CROSSREF_MATCH_RATE_MIN = 0.80          # K5 (per-pack threshold)
KPI_CROSSREF_COMPLIANT_PACK_RATE_MIN = 0.80 # K5 (fleet threshold)
KPI_AUDIT_COMPLETENESS = 1.00               # K6 — 100% required

# F3 monitoring: if SMALL_DELTA_RISK dismissal rate exceeds this over 30 days,
# pause flag generation and trigger review (APD §7 F3).
FLAG_DISMISSAL_RATE_PAUSE_THRESHOLD = 0.50

# Claim extraction confidence threshold (APD §5 A1, §7 F1)
CLAIM_CONFIDENCE_THRESHOLD = 0.60

# E2 trigger: if >30% of claims are low-confidence, escalate to AE (APD §6 E2)
LOW_CONFIDENCE_CLAIM_RATE_E2 = 0.30

# E1 trigger: if >20% of references fail Crossref match (APD §6 E1, §5 A2)
CROSSREF_FAILURE_RATE_E1 = 0.20

# AE review baseline before agent (used to measure K2 improvement)
AE_REVIEW_TIME_BASELINE_MINUTES = 20


# ---------------------------------------------------------------------------
# Escalation trigger IDs  (APD §6)
# ---------------------------------------------------------------------------

class EscalationTrigger(str, Enum):
    E1 = "E1"   # >20% references fail Crossref match → AE at pack delivery
    E2 = "E2"   # A1 extraction confidence <0.6 for >30% claims → AE before proximity map
    E3 = "E3"   # OPTICS_RISK_VENUE flag → EiC (Prof. Eleanor Whittaker) within 3 bd
    E4 = "E4"   # AE marks BP-5 → EiC + AE joint review within 5 bd
    E5 = "E5"   # Borderline-reject language in template → EiC rewrite within 3 bd
    E6 = "E6"   # ScholarOne API failure → Editorial Assistant + publisher IT; 4h SLA
    E7 = "E7"   # A9 audit trail write fails → EA manual completion within 1 bd


@dataclass(frozen=True)
class EscalationDefinition:
    trigger_id: EscalationTrigger
    trigger: str
    escalate_to: str
    response_sla: str


ESCALATION_DEFINITIONS: dict[EscalationTrigger, EscalationDefinition] = {
    EscalationTrigger.E1: EscalationDefinition(
        trigger_id=EscalationTrigger.E1,
        trigger=">20% of references fail Crossref match",
        escalate_to="AE (assigned)",
        response_sla="At pack delivery",
    ),
    EscalationTrigger.E2: EscalationDefinition(
        trigger_id=EscalationTrigger.E2,
        trigger="A1 extraction confidence <0.6 for >30% of claims",
        escalate_to="AE (assigned)",
        response_sla="Before AE reviews proximity map",
    ),
    EscalationTrigger.E3: EscalationDefinition(
        trigger_id=EscalationTrigger.E3,
        trigger="OPTICS_RISK_VENUE flag triggered",
        escalate_to="Prof. Eleanor Whittaker (EiC)",
        response_sla="EiC reviews within 3 business days",
    ),
    EscalationTrigger.E4: EscalationDefinition(
        trigger_id=EscalationTrigger.E4,
        trigger="AE marks case as BP-5 (borderline novelty — substance/optics conflict)",
        escalate_to="EiC + AE joint review",
        response_sla="EiC and AE consult within 5 business days",
    ),
    EscalationTrigger.E5: EscalationDefinition(
        trigger_id=EscalationTrigger.E5,
        trigger="Rationale template requires borderline-reject language — EiC rewrite trigger",
        escalate_to="Prof. Eleanor Whittaker (EiC)",
        response_sla="EiC reviews and edits draft within 3 business days",
    ),
    EscalationTrigger.E6: EscalationDefinition(
        trigger_id=EscalationTrigger.E6,
        trigger="ScholarOne API failure — any agent workflow step cannot complete",
        escalate_to="Editorial Assistant + publisher IT",
        response_sla="4-hour IT response SLA",
    ),
    EscalationTrigger.E7: EscalationDefinition(
        trigger_id=EscalationTrigger.E7,
        trigger="Audit trail write (A9) fails after human decision recorded",
        escalate_to="Editorial Assistant",
        response_sla="EA manually completes within 1 business day",
    ),
}


# ---------------------------------------------------------------------------
# Failure mode codes  (APD §7)
# ---------------------------------------------------------------------------

class FailureMode(str, Enum):
    F1 = "F1"   # Claim extraction misses primary contribution
    F2 = "F2"   # Crossref coverage gaps for emerging-field papers
    F3 = "F3"   # Flag vocabulary drift — SMALL_DELTA_RISK on genuinely novel papers
    F4 = "F4"   # A8 draft rationale used as-is without human fill
    F5 = "F5"   # ScholarOne schema changes break A1 ingestion
    F6 = "F6"   # Audit trail write failure creates undocumented decision
    F7 = "F7"   # AE Tracker data read without governance confirmation
