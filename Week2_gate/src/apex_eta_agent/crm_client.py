"""CRM client Protocol and fixture for the Apex ETA Lookup Agent.

The production target is the Salesforce REST API.
Because Salesforce cannot be called in tests, all test code uses FixtureCrmClient.

GAP Q1: Salesforce endpoint base URL, org ID, and auth scheme are not specified
        in the APD.  The Protocol defines the contract; the real SalesforceCrmClient
        implementation is a stub that raises NotImplementedError.

GAP Q2: Actual Salesforce field API names (e.g. route_code, driver_id,
        scheduled_window_start) are not specified. The fixture uses the names from
        the APD; a real implementation must map these to org-specific field names.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Optional, Protocol, runtime_checkable

from .models import CrmMatchResult, CrmCaseRecord, DeliveryStatusRecord
from .enums import EscalationTrigger


# ---------------------------------------------------------------------------
# Protocol — contract every CRM client must satisfy
# ---------------------------------------------------------------------------

@runtime_checkable
class CrmClient(Protocol):
    """Protocol for Salesforce CRM interactions required by the ETA agent."""

    def match_customer_and_order(
        self,
        order_number_candidate: Optional[str],
        customer_id_candidate: Optional[str],
    ) -> CrmMatchResult:
        """Query CRM and return a match result with confidence score.

        Activity A2.  match_confidence < 0.8 must trigger ET-01.
        """
        ...

    def get_delivery_status(self, order_id: str) -> DeliveryStatusRecord:
        """Retrieve delivery status and scheduled window for a confirmed order.

        Activity A3.
        """
        ...

    def get_repeat_contact_count(
        self, order_id: str, within_hours: int = 48
    ) -> int:
        """Return the number of contacts logged against this order in the last N hours.

        Used to detect ET-06 (third+ contact within 48 hours).

        GAP Q5: It is unclear whether this is a CRM case query or a separate
                counter.  The fixture returns 1 (no escalation) by default.
        """
        ...

    def write_case_record(self, record: CrmCaseRecord) -> str:
        """Write the completed case record to CRM.  Returns the CRM case ID.

        Activity A9.
        """
        ...


# ---------------------------------------------------------------------------
# Production stub — raises NotImplementedError with clear explanation
# ---------------------------------------------------------------------------

class SalesforceCrmClient:
    """Salesforce REST API implementation of CrmClient.

    NOT IMPLEMENTED — blocked pending:
      - Salesforce endpoint base URL and org ID (GAP Q1)
      - OAuth 2.0 client credentials / connected app configuration (GAP Q1)
      - Confirmed Salesforce field API names for Order, Route, Driver objects (GAP Q2)

    Replace this stub with a real implementation once the above are confirmed.
    """

    def match_customer_and_order(
        self,
        order_number_candidate: Optional[str],
        customer_id_candidate: Optional[str],
    ) -> CrmMatchResult:
        raise NotImplementedError(
            "SalesforceCrmClient.match_customer_and_order is not implemented. "
            "Blocked: Salesforce endpoint URL, org ID, and field API names are not "
            "specified in the Agent Purpose Document (GAP Q1, Q2)."
        )

    def get_delivery_status(self, order_id: str) -> DeliveryStatusRecord:
        raise NotImplementedError(
            "SalesforceCrmClient.get_delivery_status is not implemented. "
            "Blocked: Salesforce endpoint URL and Order object field schema unknown (GAP Q1, Q2)."
        )

    def get_repeat_contact_count(
        self, order_id: str, within_hours: int = 48
    ) -> int:
        raise NotImplementedError(
            "SalesforceCrmClient.get_repeat_contact_count is not implemented. "
            "Blocked: unsure whether this is a CRM case query or separate counter (GAP Q5)."
        )

    def write_case_record(self, record: CrmCaseRecord) -> str:
        raise NotImplementedError(
            "SalesforceCrmClient.write_case_record is not implemented. "
            "Blocked: Salesforce endpoint URL and Case object field schema unknown (GAP Q1, Q2)."
        )


# ---------------------------------------------------------------------------
# Fixture — hardcoded test data, no network calls
# ---------------------------------------------------------------------------

_NOW = datetime(2026, 5, 6, 9, 0, 0, tzinfo=timezone.utc)
_WINDOW_START = datetime(2026, 5, 6, 12, 0, 0, tzinfo=timezone.utc)
_WINDOW_END = datetime(2026, 5, 6, 16, 0, 0, tzinfo=timezone.utc)


class FixtureCrmClient:
    """Hardcoded test-double for CrmClient.  No network calls.

    Scenarios available via the `scenario` constructor parameter:
      "standard"          — high-confidence match, STANDARD delivery in progress
      "low_confidence"    — match_confidence < 0.8, triggers ET-01
      "exception_failed"  — delivery_status = 'Delivery Failed', triggers ET-02
      "exception_diverted"— delivery_status = 'Route Diverted', triggers ET-02
      "not_dispatched"    — delivery_status = 'Not Dispatched', triggers ET-02
      "stale_crm"         — last_crm_update 35 min ago, is_crm_data_stale = True
      "no_order_number"   — order_number_candidate is None → confidence 0.0
      "repeat_contact"    — get_repeat_contact_count returns 3 (triggers ET-06)
      "exception_damage"  — exception_flags includes 'damaged', triggers ET-04 path
    """

    SCENARIOS = (
        "standard",
        "low_confidence",
        "exception_failed",
        "exception_diverted",
        "not_dispatched",
        "stale_crm",
        "no_order_number",
        "repeat_contact",
        "exception_damage",
    )

    def __init__(self, scenario: str = "standard") -> None:
        if scenario not in self.SCENARIOS:
            raise ValueError(f"Unknown fixture scenario '{scenario}'. Choose from: {self.SCENARIOS}")
        self.scenario = scenario

    # ------------------------------------------------------------------
    # A2 — match_customer_and_order
    # ------------------------------------------------------------------

    def match_customer_and_order(
        self,
        order_number_candidate: Optional[str],
        customer_id_candidate: Optional[str],
    ) -> CrmMatchResult:
        if self.scenario == "no_order_number" or order_number_candidate is None:
            return CrmMatchResult(
                customer_id=None,
                order_id=None,
                match_confidence=0.0,
                crm_status="unknown",
                route_code=None,
                driver_id=None,
                depot=None,
                escalation_trigger=EscalationTrigger.ET_01,
                escalation_reason="No order number extractable from inquiry text.",
            )
        if self.scenario == "low_confidence":
            return CrmMatchResult(
                customer_id="CUST-002",
                order_id="ORD-56789",
                match_confidence=0.65,
                crm_status="In Progress",
                route_code="RT-22",
                driver_id="DRV-007",
                depot="Birmingham",
                escalation_trigger=EscalationTrigger.ET_01,
                escalation_reason="Partial order number match; multiple candidates found.",
            )
        # All other scenarios: high-confidence match
        return CrmMatchResult(
            customer_id="CUST-001",
            order_id="ORD-12345",
            match_confidence=0.97,
            crm_status="In Progress" if self.scenario not in (
                "exception_failed", "exception_diverted", "not_dispatched", "exception_damage"
            ) else "Exception",
            route_code="RT-07",
            driver_id="DRV-042",
            depot="Manchester",
        )

    # ------------------------------------------------------------------
    # A3 — get_delivery_status
    # ------------------------------------------------------------------

    def get_delivery_status(self, order_id: str) -> DeliveryStatusRecord:
        last_update = _NOW - timedelta(minutes=35) if self.scenario == "stale_crm" else _NOW - timedelta(minutes=5)
        is_stale = self.scenario == "stale_crm"

        scenario_map: dict[str, tuple[str, list[str]]] = {
            "standard":            ("In Progress",     []),
            "low_confidence":      ("In Progress",     []),
            "exception_failed":    ("Delivery Failed", ["delivery_failed"]),
            "exception_diverted":  ("Route Diverted",  ["route_diverted"]),
            "not_dispatched":      ("Not Dispatched",  ["not_dispatched"]),
            "stale_crm":           ("In Progress",     []),
            "no_order_number":     ("unknown",         []),
            "repeat_contact":      ("In Progress",     []),
            "exception_damage":    ("In Progress",     ["damaged"]),
        }

        status_str, flags = scenario_map.get(self.scenario, ("unknown", []))

        return DeliveryStatusRecord(
            delivery_status=status_str,
            scheduled_window_start=_WINDOW_START,
            scheduled_window_end=_WINDOW_END,
            last_crm_update_timestamp=last_update,
            exception_flags=flags,
            is_crm_data_stale=is_stale,
        )

    # ------------------------------------------------------------------
    # ET-06 — get_repeat_contact_count
    # ------------------------------------------------------------------

    def get_repeat_contact_count(
        self, order_id: str, within_hours: int = 48
    ) -> int:
        return 3 if self.scenario == "repeat_contact" else 1

    # ------------------------------------------------------------------
    # A9 — write_case_record
    # ------------------------------------------------------------------

    def write_case_record(self, record: CrmCaseRecord) -> str:
        """Simulate a successful CRM write, returning a fake case ID."""
        return f"CASE-FIXTURE-{record.order_id or 'UNKNOWN'}-001"
