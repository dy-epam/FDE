"""ETA inquiry pipeline — orchestrates A1 through A9 for Wave 1.

This module ties the individual activity functions together into a single
callable pipeline.  It is the entry point for the agent runtime.

The pipeline is purely functional: it returns a PipelineResult dataclass
containing all artefacts produced and all escalations fired.  It does not
perform any side effects beyond writing the CRM case record (A9), which
requires a human confirmation signal.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .activities import (
    a1_receive_and_parse,
    a2_crm_match,
    a3_get_delivery_status,
    a4_classify_status,
    a5_assemble_response_draft,
    a8_route_exception,
    a9_log_case,
)
from .crm_client import CrmClient
from .enums import Channel, DeliveryStatusClassification, EscalationTrigger, ResolutionType
from .models import (
    CrmCaseRecord,
    CrmMatchResult,
    DeliveryStatusRecord,
    EscalationNotification,
    EscalationPackage,
    InquiryRecord,
    ResponseDraft,
    StatusClassification,
)


@dataclass
class PipelineResult:
    """All artefacts and escalations produced by a single pipeline run."""
    inquiry: InquiryRecord
    match: Optional[CrmMatchResult] = None
    delivery_status: Optional[DeliveryStatusRecord] = None
    classification: Optional[StatusClassification] = None
    response_draft: Optional[ResponseDraft] = None
    escalation_package: Optional[EscalationPackage] = None
    case_record: Optional[CrmCaseRecord] = None
    escalations: list[EscalationNotification] = field(default_factory=list)
    halted_at: Optional[str] = None    # Activity name if pipeline halted early
    halt_reason: str = ""

    @property
    def requires_human_action(self) -> bool:
        """True if any escalation requires immediate human action before proceeding."""
        blocking = {EscalationTrigger.ET_01, EscalationTrigger.ET_02, EscalationTrigger.ET_04}
        return any(e.trigger in blocking for e in self.escalations)


def run_intake_pipeline(
    raw_message: str,
    crm: CrmClient,
    channel: Optional[Channel] = None,
    customer_id: Optional[str] = None,
) -> PipelineResult:
    """Run the Wave 1 ETA inquiry pipeline from A1 to A5 (or A8 for exceptions).

    A9 (CRM case logging) is NOT called by this function — it requires an
    explicit human confirmation signal (human_approver_id).  Call
    run_case_closure() after the human has reviewed the draft.

    Pipeline halts early if:
      - ET-04 fires at A1 (damage/complaint keyword) → halt after A1
      - ET-01 fires at A2 (low confidence match) → halt after A2, awaiting human
      - A4 = EXCEPTION → proceeds to A8 (escalation), then halts (no draft)
      - ET-05 fires (CRM unavailable) → halt at A3
    """
    all_escalations: list[EscalationNotification] = []

    # ---- A1 ----
    inquiry, a1_escalations = a1_receive_and_parse(raw_message, channel, customer_id)
    all_escalations.extend(a1_escalations)

    # ET-04 at A1: halt immediately — no ETA response permitted
    if any(e.trigger == EscalationTrigger.ET_04 for e in a1_escalations):
        return PipelineResult(
            inquiry=inquiry,
            escalations=all_escalations,
            halted_at="A1",
            halt_reason="ET-04: damage/complaint keyword detected. No ETA response to be sent.",
        )

    # ---- A2 ----
    match, a2_escalations = a2_crm_match(inquiry, crm)
    all_escalations.extend(a2_escalations)

    # ET-01: halt — human must confirm order before A3 can proceed
    if any(e.trigger == EscalationTrigger.ET_01 for e in a2_escalations):
        return PipelineResult(
            inquiry=inquiry,
            match=match,
            escalations=all_escalations,
            halted_at="A2",
            halt_reason="ET-01: low CRM match confidence. Awaiting human manual order confirmation.",
        )

    # ---- A3 ----
    try:
        delivery_status, a3_escalations = a3_get_delivery_status(match, crm)
    except Exception as exc:
        return PipelineResult(
            inquiry=inquiry,
            match=match,
            escalations=all_escalations,
            halted_at="A3",
            halt_reason=f"ET-05: CRM API error: {exc}",
        )
    all_escalations.extend(a3_escalations)

    # ---- A4 ----
    classification, a4_escalations = a4_classify_status(
        inquiry, delivery_status, crm, confirmed_order_id=match.order_id
    )
    all_escalations.extend(a4_escalations)

    if classification.classification == DeliveryStatusClassification.EXCEPTION:
        # ---- A8 ----
        escalation_pkg, a8_escalations = a8_route_exception(
            inquiry, match, delivery_status, classification
        )
        all_escalations.extend(a8_escalations)
        return PipelineResult(
            inquiry=inquiry,
            match=match,
            delivery_status=delivery_status,
            classification=classification,
            escalation_package=escalation_pkg,
            escalations=all_escalations,
            halted_at="A8",
            halt_reason="EXCEPTION: case routed to handler. No response draft generated.",
        )

    # ---- A5 ----
    draft = a5_assemble_response_draft(inquiry, match, delivery_status)

    return PipelineResult(
        inquiry=inquiry,
        match=match,
        delivery_status=delivery_status,
        classification=classification,
        response_draft=draft,
        escalations=all_escalations,
    )


def run_case_closure(
    pipeline_result: PipelineResult,
    crm: CrmClient,
    human_approver_id: str,
    approved_to_send: Optional[bool] = None,
    agent_review_notes: str = "",
    outcome_notes: str = "",
) -> CrmCaseRecord:
    """A9: log the completed case after human confirmation.

    Call this after the human agent has reviewed the draft and either:
      - Set approved_to_send=True (standard response will be sent by human)
      - Set approved_to_send=False (override; triggers ET-07 pattern tracking)
      - Confirmed an escalation was resolved

    If approved_to_send=False, an ET-07 escalation notification is appended to
    pipeline_result.escalations for weekly pattern tracking by the team lead.
    """
    if pipeline_result.response_draft is not None:
        pipeline_result.response_draft.approved_to_send = approved_to_send
        pipeline_result.response_draft.agent_review_notes = agent_review_notes

        if approved_to_send is False:
            pipeline_result.escalations.append(
                EscalationNotification(
                    trigger=EscalationTrigger.ET_07,
                    order_id=pipeline_result.match.order_id if pipeline_result.match else None,
                    customer_id=pipeline_result.match.customer_id if pipeline_result.match else None,
                    detail=(
                        f"ET-07: Human agent {human_approver_id} set 'Approved to send: NO'. "
                        "Pattern tracked for weekly team lead review."
                    ),
                )
            )

    resolution = (
        ResolutionType.STANDARD_RESPONSE_SENT
        if approved_to_send is True
        else ResolutionType.ESCALATED_EXCEPTION
        if pipeline_result.escalation_package is not None
        else ResolutionType.CLOSED_NO_SEND
    )

    return a9_log_case(
        inquiry=pipeline_result.inquiry,
        match=pipeline_result.match or CrmMatchResult(  # type: ignore[arg-type]
            customer_id=None, order_id=None, match_confidence=0.0,
            crm_status="unknown", route_code=None, driver_id=None, depot=None,
        ),
        draft=pipeline_result.response_draft,
        escalation_package=pipeline_result.escalation_package,
        resolution_type=resolution,
        human_approver_id=human_approver_id,
        outcome_notes=outcome_notes,
        crm=crm,
    )
