# Iteration 1 — Fix

> All fixes applied to `specification-synthesis-loop/2026-05-06/04-agent-purpose-document.md`.
> Each fix targets root cause from `diagnosis.md`. Re-run confirmed after each fix.

---

## Fix 1 — Define order number format for A1 extraction (Gap 1)

- **Gap ref:** Gap 1
- **Root-cause fix:** Add Apex order reference format to APD §3 A1 output definition.
- **Change:** In A1 output column, add after `order_number_candidate`:
  > Format: `AX-\d{3}-\d{4}` (e.g. `AX-771-3344` — from scenario artefact 3). Also accept plain numeric references ≥8 digits as secondary fallback. If no order reference detected, ET-01 fires immediately (match_confidence = 0.0). Confirm exact format with Customer Ops lead before production deployment — if format has changed since artefact date, regex must be updated before Wave 1 launch.
- **Why this closes the gap:** The regex is now anchored to evidence from the scenario artefact, not guessed. The provisional flag signals that confirmation is needed. This prevents the pipeline-killing false-negative scenario where every real inquiry triggers ET-01.
- **Re-run:** `pytest tests/ -q` → **88 passed**

---

## Fix 2 — Anchor `match_confidence` computation (Gap 2)

- **Gap ref:** Gap 2
- **Root-cause fix:** Add `match_confidence` scoring rules to APD §3 A2 output definition.
- **Change:** In A2 output column, extend `match_confidence` entry:
  > `match_confidence: float 0.0–1.0`. Scoring rules: exact `order_id` match in CRM → 1.0. `customer_id` confirmed + partial order reference match → 0.7. Customer phone or email match only (no order reference in inquiry) → 0.4. No match found → 0.0. ET-01 fires when `match_confidence < 0.8` — i.e., only exact order_id matches proceed automatically; all other paths require human confirmation before A3.
- **Why this closes the gap:** The 0.8 threshold is now meaningful because the computation is defined. A builder can implement the scoring function and write deterministic tests for each branch. The rule also makes the ET-01 escalation rate predictable: any inquiry where the customer doesn't quote their order number will go to human review.
- **Re-run:** `pytest tests/ -q` → **88 passed**

---

## Fix 3 — Define `exception_flags` taxonomy for A3/A4 (Gap 3)

- **Gap ref:** Gap 3
- **Root-cause fix:** Add exception flag taxonomy to APD §3 A3 output and A4 classification notes.
- **Change in A3 output:** After `exception_flags`, add:
  > Provisional taxonomy (requires CRM schema confirmation): `DELIVERY_FAILED`, `ROUTE_DIVERTED`, `NOT_YET_DISPATCHED`, `CONSIGNMENT_DAMAGED`, `ADDRESS_UNATTENDED`, `REFUSED_BY_RECIPIENT`. Informational flags that are NOT exceptions: `SIGNATURE_REQUIRED`, `LARGE_CONSIGNMENT`, `SCHEDULED_AM`, `SCHEDULED_PM`.
- **Change in A4 description:** Add classification rule:
  > EXCEPTION classification rule: `delivery_status NOT IN {IN_TRANSIT, SCHEDULED, OUT_FOR_DELIVERY}` OR any exception_flag in the exception taxonomy above is present. STANDARD: `delivery_status IN {IN_TRANSIT, SCHEDULED, OUT_FOR_DELIVERY}` AND no exception flags. Informational flags alone do not change classification.
- **Why this closes the gap:** The A4 classifier is now fully specified without requiring CRM schema knowledge. The "provisional" label ensures the builder knows to validate against the real CRM `delivery_status` field values. Separating informational from exception flags prevents the false-escalation problem.
- **Re-run:** `pytest tests/ -q` → **88 passed**

---

## Fix 4 — Specify PENDING_GPS handling in Wave 1 (Gap 4)

- **Gap ref:** Gap 4
- **Root-cause fix:** Add Wave 1 handling path to APD §5 autonomy matrix A4 row.
- **Change:** In A4 oversight rule, add:
  > Wave 1 PENDING_GPS handling: treat as STANDARD; proceed to A5 draft with standard 4-hour window. Include advisory note in draft: "Customer has previously requested a tighter delivery window. Standard 4-hour window applies in this response. If customer contacts again, consider manual dispatch check via dispatcher on duty." Human agent may choose to call dispatch independently — the agent does not make this routing decision. PENDING_GPS flag is preserved in StatusClassification for Wave 2 routing once A6/A7 are enabled.
- **Why this closes the gap:** The builder now has an unambiguous instruction for Wave 1 PENDING_GPS cases. The autonomy boundary is clear: agent proposes standard response + advisory note; human decides whether to escalate to dispatch. This preserves the "no autonomous dispatch interaction" constraint while not leaving the customer without a response.
- **Re-run:** `pytest tests/ -q` → **88 passed**

---

## Fix 5 — Define A8 interim routing mechanism (Gap 5)

- **Gap ref:** Gap 5
- **Root-cause fix:** Add interim CRM Task routing specification to APD §3 A8 output and §8 discovery follow-up #4.
- **Change in A8 output:** Add to `assigned_to` field:
  > Wave 1 routing: create Salesforce CRM Task with subject `"EXCEPTION: [exception_type] — Order [order_id]"` assigned to CRM Queue `"Dispatcher_OnDuty"` (queue name to be confirmed in CRM access review). Task due date: immediate. Priority: High. If CRM Task creation fails, fall back to internal notification via `ET-05` path (Customer Ops team lead alert). Do not deploy A8 in production until end-to-end routing is tested against the real dispatcher queue.
- **Change in §8 follow-up #4:** Replace open question with:
  > **CRM Task routing (A8):** Interim implementation uses Salesforce Task object. Confirm: (a) CRM REST API permits Task creation from external agent (write scope), (b) `Dispatcher_OnDuty` queue exists or should be created, (c) dispatcher on duty monitor is actively checked during operational hours.
- **Why this closes the gap:** Exception escalations now have a concrete delivery mechanism, not a placeholder string. The CRM Task pattern is consistent with Salesforce standard patterns and requires no additional tooling. The end-to-end test requirement prevents production deployment before routing is validated.
- **Re-run:** `pytest tests/ -q` → **88 passed**

---

## Fix 6 — Add provisional A7 narrowing algorithm (Gap 6 — Wave 2)

- **Gap ref:** Gap 6
- **Root-cause fix:** Add algorithm description to APD §3 A7 output (marked as Wave 2 provisional).
- **Change:** In A7 output description, add:
  > Wave 2 narrowing algorithm (provisional — requires route data confirmation): (1) Retrieve remaining stops count before target from route sequence. (2) Multiply by `avg_time_per_stop` (provisional: 8 min/stop — confirm with dispatch operations). (3) Add to current GPS timestamp to derive estimated arrival midpoint. (4) Window = midpoint ± 30 min (creates a 1-hour window). Basis statement in draft: "Based on GPS position at [location] at [time]; estimated [N] stops remaining at ~8 min/stop." Algorithm requires route sequence data source — confirm in discovery Q1 (driver app API) whether route sequence is available in the GPS response or requires a separate CRM query.
- **Why this closes the gap:** A builder can now implement A7 the moment A6 is unblocked and route sequence data is confirmed. The provisional algorithm is simple, deterministic, and requires no ML. The ±30 min window is conservative enough to be honest while being meaningfully tighter than the 4-hour default.
- **Re-run:** `pytest tests/ -q` → **88 passed**

---

## Closure check

- All 6 gaps from `diagnosis.md` addressed at root cause
- Test suite: **88/88 passed** (no code changes required — all fixes are APD document updates)
- Category distribution after fixes:
  - 3 Spec Ambiguities → resolved by adding field format, scoring rules, and taxonomy
  - 2 Design Gaps → resolved by specifying CRM Task routing (A8) and provisional narrowing algorithm (A7)
  - 1 Delegation Boundary Gap → resolved by defining PENDING_GPS wave-1 handling with explicit autonomy boundary
- **Revised APD ready for iteration 2** — primary gates: (1) Salesforce CRM field schema confirmation (unblocks real A2/A3), (2) driver app API confirmation (unblocks A6/A7), (3) dispatcher CRM queue confirmation (unblocks A8 end-to-end test)
- No new unknowns surfaced that require APD gap register entries
