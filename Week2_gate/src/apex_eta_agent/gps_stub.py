"""Wave 2 GPS activity Protocol stubs — A6 and A7.

These activities are BLOCKED pending:
  - Driver app internal REST API endpoint confirmation (IT team)
  - Auth scheme and credentials for driver app API
  - GPS field schema (lat/lon field names, timestamp format, route_progress field)

Both activities are feature-flagged OFF by default (APD §7, F7):
  "A6/A7 feature-flagged OFF by default; activation requires IT confirmation
   + team lead approval."

Usage:
  - GpsClient is a Protocol that defines the contract any GPS integration must satisfy.
  - NullGpsClient is the default Wave 1 implementation — raises NotImplementedError
    with a clear explanation.
  - When the driver app API is confirmed, replace NullGpsClient with a concrete
    DriverAppGpsClient that satisfies this Protocol.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from .models import GpsRecord, NarrowedEtaEstimate
from .models import CrmMatchResult, DeliveryStatusRecord


# ---------------------------------------------------------------------------
# GpsClient Protocol
# ---------------------------------------------------------------------------

@runtime_checkable
class GpsClient(Protocol):
    """Protocol for driver app GPS API integration (Wave 2, GATED)."""

    def get_driver_last_ping(self, driver_id: str) -> GpsRecord:
        """Retrieve the most recent GPS ping for the given driver.

        Activity A6.
        Raises NotImplementedError if the driver app API is not confirmed.
        """
        ...

    def is_feature_enabled(self) -> bool:
        """Return True only if the GPS feature flag has been activated.

        Activation requires: IT endpoint confirmation + team lead approval (APD F7).
        """
        ...


# ---------------------------------------------------------------------------
# A6 stub — GPS last-ping retrieval
# ---------------------------------------------------------------------------

class NullGpsClient:
    """Default Wave 1 GPS client — all methods raise NotImplementedError.

    BLOCKED:
      - Driver app internal REST API not confirmed (IT team must confirm endpoint,
        auth, and GPS field schema before implementation can begin).
      - See APD §2 Out of Scope: "Providing GPS location data in Wave 1 —
        blocked until driver app API confirmed."
      - See APD §8 Buildability Split: A6, A7 listed under 'Blocked pending integration'.
    """

    def is_feature_enabled(self) -> bool:
        return False  # Feature flag OFF by default (APD F7)

    def get_driver_last_ping(self, driver_id: str) -> GpsRecord:
        raise NotImplementedError(
            "A6 (GPS last-ping) is not implemented. "
            "BLOCKED: Driver app internal REST API endpoint, auth scheme, and GPS field schema "
            "have not been confirmed by the IT team. "
            "This activity is Wave 2 only. Activation requires IT endpoint confirmation "
            "and team lead approval (APD §7 F7, §8 Blocked pending integration)."
        )


# ---------------------------------------------------------------------------
# A6 — activity function stub
# ---------------------------------------------------------------------------

def a6_get_gps_last_ping(
    match: CrmMatchResult,
    gps_client: GpsClient,
) -> GpsRecord:
    """Activity A6: retrieve GPS last-ping from driver app (Wave 2, GATED).

    BLOCKED — see NullGpsClient docstring.
    """
    if not gps_client.is_feature_enabled():
        raise NotImplementedError(
            "a6_get_gps_last_ping: GPS feature flag is OFF. "
            "Wave 2 is not active. Blocked until driver app API is confirmed by IT team."
        )
    if match.driver_id is None:
        raise ValueError("A6 requires a confirmed driver_id from A2.")
    return gps_client.get_driver_last_ping(match.driver_id)


# ---------------------------------------------------------------------------
# A7 — activity function stub
# ---------------------------------------------------------------------------

def a7_generate_narrowed_eta(
    gps_record: GpsRecord,
    status: DeliveryStatusRecord,
    delivery_sequence_position: int | None = None,
) -> NarrowedEtaEstimate:
    """Activity A7: generate narrowed ETA estimate from GPS data (Wave 2, GATED).

    BLOCKED:
      - Depends on A6 (GPS last-ping) which is blocked (see above).
      - Narrowing algorithm requires: confirmed GPS field schema, route data model,
        and delivery sequence position — none of these are specified in the APD.
      - The APD specifies the output must carry an explicit basis statement and
        must be labelled 'estimated, not confirmed'.

    This stub raises NotImplementedError. No implementation is possible until A6
    is unblocked and the ETA narrowing algorithm is defined.
    """
    raise NotImplementedError(
        "a7_generate_narrowed_eta: Wave 2 narrowed ETA is not implemented. "
        "BLOCKED: depends on A6 (GPS last-ping, blocked pending driver app API confirmation). "
        "Additionally, the ETA narrowing algorithm, route data model, and delivery sequence "
        "position source are not specified in the Agent Purpose Document."
    )
