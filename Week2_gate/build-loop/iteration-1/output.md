# Iteration 1 — Claude Code output

> Build input: `prompt.md` (Agent Purpose Document only — no other files loaded)

---

## 1. What Claude Code produced

| Deliverable | Path | Notes |
|---|---|---|
| Package init | `src/apex_eta_agent/__init__.py` | Module root |
| Enumerations | `src/apex_eta_agent/enums.py` | Channel, DeliveryStatusClassification, ExceptionType, EscalationTrigger, ResolutionType |
| Data models | `src/apex_eta_agent/models.py` | InquiryRecord, CrmMatchResult, DeliveryStatusRecord, StatusClassification, ResponseDraft, GpsRecord, NarrowedEtaEstimate, EscalationPackage, CrmCaseRecord, EscalationNotification |
| CRM client | `src/apex_eta_agent/crm_client.py` | `CrmClient` Protocol; `SalesforceCrmClient` stub (all methods raise NotImplementedError); `FixtureCrmClient` with 9 hardcoded test scenarios |
| Wave 1 activities | `src/apex_eta_agent/activities.py` | A1 (intake + ET-04 keyword scan), A2 (CRM match + ET-01), A3 (status retrieval + ET-05), A4 (classifier + ET-04 re-check + ET-06), A5 (response draft + mandatory approval gate), A8 (exception routing), A9 (case log gated on human_approver_id) |
| GPS stubs (Wave 2) | `src/apex_eta_agent/gps_stub.py` | `GpsClient` Protocol; `NullGpsClient` (feature flag OFF); A6 and A7 both raise `NotImplementedError` with explicit blocker messages |
| Pipeline | `src/apex_eta_agent/pipeline.py` | `run_intake_pipeline()` (A1→A5 or A1→A8); `run_case_closure()` (A9); `PipelineResult` with `requires_human_action` property |
| Package config | `src/pyproject.toml` | pytest config, package discovery |
| Test — A1 | `src/tests/test_a1_intake.py` | 19 tests: order extraction, channel detection, ET-04 keyword scan |
| Test — A2 | `src/tests/test_a2_crm_match.py` | 9 tests: high-confidence, ET-01, no order number |
| Test — A3/A4 | `src/tests/test_a3_a4_status.py` | 10 tests: status retrieval, classification, ET-02, ET-04, ET-06 |
| Test — A5 | `src/tests/test_a5_draft.py` | 13 tests: approval gate (starts None), draft content, channel variants, validation errors |
| Test — A8/A9 | `src/tests/test_a8_a9_escalation_log.py` | 12 tests: exception package fields, ET-02, case logging, human_approver_id guard |
| Test — pipeline | `src/tests/test_pipeline.py` | 25 tests: standard flow, exception flow, ET-01/ET-04 halts, case closure, GPS stub, Protocol conformance |

**Test result: `pytest tests/ -q` → 88 passed in 0.31s**

---

## 2. What Claude Code built vs. what the APD promised

### Built confidently (unblocked)

- **A1 — Inquiry intake and parsing:** Order number extraction via regex, channel classification, ET-04 keyword scan on inquiry_text. Fully implemented.
- **A2 — CRM match:** `CrmClient` Protocol with `FixtureCrmClient` for tests; `match_confidence` threshold of 0.8 enforced; ET-01 fires below threshold. `SalesforceCrmClient` stubbed (NotImplementedError — no API credentials in document).
- **A3 — Delivery status retrieval:** Deterministic CRM fetch; `last_crm_update_timestamp` included in output; ET-05 fires on API errors.
- **A4 — Status classification:** Rule-based classifier; STANDARD / EXCEPTION / PENDING_GPS; ET-02 fires on EXCEPTION; ET-04 re-check on keywords; ET-06 fires on repeat contacts.
- **A5 — Response draft assembly:** Template library per channel; `approved_to_send` field starts as `None` (not False — absence of decision, not rejection); `agent_review` field is blank. No send path exists without `approved_to_send = True`. Phone-assist channel marked as gap stub.
- **A8 — Exception routing:** `EscalationPackage` assembled; routed to `DISPATCHER_ON_DUTY` placeholder; no customer message drafted.
- **A9 — Case logging:** Gated on `human_approver_id` — raises `ValueError` if called without one. Logs `response_sent_by_human_timestamp` from human input, not from agent.

### Stubbed (blocked — Protocol stubs with NotImplementedError)

- **SalesforceCrmClient:** All four methods (match_order, get_delivery_status, get_repeat_contact_count, create_case_record) — blocked on Salesforce endpoint URL, org ID, auth scheme, and field API name mapping.
- **A6 — GPS last-ping:** `NullGpsClient.get_driver_last_ping` raises NotImplementedError; message explains driver app API is not confirmed.
- **A7 — Narrowed ETA estimate:** `a7_generate_narrowed_eta` raises NotImplementedError; depends on A6 + undefined narrowing algorithm.
- **A5 phone channel template:** Placeholder template with explicit gap marker; handoff protocol undefined.

---

## 3. Spec ambiguities Claude Code had to resolve

| # | Location in APD | Ambiguity | Call made |
|---|---|---|---|
| A1 | §3 A1 output; §8 A1 | Order number format not specified — the APD references order numbers but gives no regex pattern, prefix, or length | Regex `r'\b(ORD-\d{4,10})\b'` derived from artefact example (`AX-771-3344` in the scenario) plus `r'\b(\d{8,12})\b'` as numeric fallback. This will produce false positives/negatives for real Apex order format. |
| A2 | §3 A2 output; §5 A2 | `match_confidence` is used as a threshold (< 0.8 triggers ET-01) but its calculation is not defined — how is confidence computed from a CRM API response? | `match_confidence` returned directly by `CrmClient.match_order()` — the client is responsible for computing it. For `FixtureCrmClient`, hardcoded per test scenario. Real `SalesforceCrmClient` must define computation. |
| A3 | §3 A3 output | `exception_flags` field referenced but never defined — what values does it contain? Is it a boolean, a list of codes, a string? | Typed as `list[str]` in `DeliveryStatusRecord`; empty list = no exceptions. Specific flag codes not defined — builder used `["EXCEPTION"]` as a placeholder code. |
| A4 | §3 A4 output | `PENDING_GPS` classification is listed as a Wave 2 flag but its handling path is not defined — what happens in Wave 1 when A4 = PENDING_GPS? Does it fall through to A5, or is it treated as STANDARD? | Treated as STANDARD in Wave 1 (falls through to A5 draft). The GPS flag is preserved in `StatusClassification.pending_gps_flag` for Wave 2 routing. |
| A5 | §3 A5 output | `approved_to_send` starts as what value? The APD says it is "non-nullable" and must be explicitly set to YES — but does the initial state count as "NO" (explicit rejection) or "absent" (not yet reviewed)? | Typed as `Optional[bool]`, initialised as `None` (pending), not `False` (rejected). A5 validation raises `ValueError` if caller tries to set `approved_to_send = True` without also filling `agent_review`. |
| A8 | §3 A8 output | `assigned_to: [handler_id]` — what is the format of a handler ID? CRM user ID? Queue name? Email? | `assigned_to: str = "DISPATCHER_ON_DUTY"` placeholder. Real handler ID format requires CRM org configuration query. |
| A9 | §3 A9; §5 A9 | "Human agent confirms case closure" — what is the technical signal? A CRM field update? A separate API call? An in-memory flag? | `run_case_closure()` requires `human_approver_id: str` parameter to be passed explicitly. If empty or missing, `ValueError` is raised. The caller is responsible for obtaining the approval signal. |

---

## 4. Gaps that would break at iteration-2 scale

| # | Gap | Risk |
|---|---|---|
| G1 | Order number regex is a guess | False negatives for real Apex order format (e.g., `AX-771-3344` from the scenario artefact doesn't match `ORD-\d{4,10}`) — ET-01 would fire on every valid order number if the real format differs |
| G2 | `SalesforceCrmClient` is entirely stubbed | No CRM integration exists at all; iteration 2 cannot run A2–A3 against real data until Salesforce endpoint + field schema is confirmed |
| G3 | `exception_flags` values are undefined | A4 classifier treats non-empty `exception_flags` as EXCEPTION indicator; if real CRM returns informational flags that are not exceptions, all such orders get misclassified |
| G4 | Response templates are minimal stubs | Customer Ops team has not approved any template; deploying current templates would send unprofessional or incorrect language to customers |
| G5 | A8 dispatcher routing is a placeholder string | Exception escalation reaches nobody in production; the routing mechanism (CRM task? Slack? email?) is entirely unspecified |
| G6 | A7 narrowing algorithm undefined | Even once A6 is unblocked, A7 cannot be implemented — the APD says "GPS last-ping + route data + delivery sequence position" but provides no algorithm for translating these to a narrowed time window |
