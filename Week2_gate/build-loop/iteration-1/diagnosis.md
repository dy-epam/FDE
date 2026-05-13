# Iteration 1 — Diagnosis

> Categories (Week 1 taxonomy + Week 2 addition):
> - **1 — Spec Ambiguity:** document gives an incomplete or inconsistent definition
> - **2 — Builder Misread:** builder misinterpreted a clear instruction
> - **3 — Test Problem:** test expectation diverges from the stated algorithm
> - **4 — Design Gap:** document is silent on something requiring a design decision
> - **5 — Delegation Boundary Gap** (Week 2): builder cannot determine autonomy level from the document alone

---

## Gap 1 — Order number format undefined

- **What was asked:** A1 extracts an order number from customer inquiry text.
- **What got built:** Regex `r'\b(ORD-\d{4,10})\b'` plus numeric fallback — both guessed from the scenario artefact (`AX-771-3344` in the ETA SMS exchange). Neither matches the actual Apex order format. Documented in `output.md` A1.
- **Evidence:** APD §3 A1 output says `order_number_candidate` but gives no format definition. The scenario artefact shows `AX-771-3344` — which does not match `ORD-` prefix. The builder derived a pattern from context rather than a specified contract.
- **Category:** 1 — Spec Ambiguity
- **Root cause:** A1 is the entry point for the entire pipeline. An incorrect order number regex triggers ET-01 on every real inquiry, making the agent useless for standard cases (K3 containment rate drops to 0%). This is not a minor gap — it is a pipeline-killing ambiguity.
- **Fix location:** APD §3 A1 output definition — add: "`order_number_candidate`: extracted using the Apex order reference format `AX-\d{3}-\d{4}` (from scenario artefact `AX-771-3344`); also accept plain numeric references ≥8 digits as fallback. Confirm exact format with Customer Ops team before production deployment."

---

## Gap 2 — `match_confidence` calculation undefined

- **What was asked:** A2 produces a `match_confidence` field; ET-01 fires if it is <0.8.
- **What got built:** `match_confidence` is returned directly by `CrmClient.match_order()` — the client is responsible for computing it. For `FixtureCrmClient`, it is hardcoded per test scenario. `SalesforceCrmClient` is entirely stubbed. Documented in `output.md` A2.
- **Evidence:** APD §3 A2 output column lists `match_confidence` and §5 uses `< 0.8` as the ET-01 threshold, but nowhere in the APD is the computation defined. The builder had to choose: implement an arbitrary scoring function, or defer to the CRM client. They deferred — which is the right call, but it means the ET-01 threshold is untestable against real data.
- **Category:** 1 — Spec Ambiguity
- **Root cause:** `match_confidence` as a threshold concept requires a defined computation to be meaningful. Without a formula (exact order number match = 1.0, partial name match = 0.5, no match = 0.0), the 0.8 threshold is unanchored — both the computation and the threshold need to be co-defined.
- **Fix location:** APD §3 A2 output — add: "`match_confidence: float 0.0–1.0`. Exact order_id match in CRM → 1.0. Customer ID match + partial order reference → 0.7. Customer phone/email match only (no order reference) → 0.4. No match → 0.0. ET-01 fires when `match_confidence < 0.8` (i.e., any path other than exact order_id match)."

---

## Gap 3 — `exception_flags` field values undefined

- **What was asked:** A3 returns `exception_flags` in the status record; A4 uses it to classify EXCEPTION.
- **What got built:** Typed as `list[str]`; empty list = no exception; any non-empty list contributes to EXCEPTION classification. Builder used `["EXCEPTION"]` as a placeholder code. Documented in `output.md` A3.
- **Evidence:** APD §3 A3 output lists `exception_flags` in the field schema but never defines what values it can contain. A4 must make classification decisions based on this field — if the real CRM returns informational flags alongside genuine exception flags, every informational delivery (e.g., "SIGNATURE_REQUIRED") would trigger ET-02 and escalate to the dispatcher.
- **Category:** 1 — Spec Ambiguity (with a 4 — Design Gap component: what values does the Salesforce CRM actually use?)
- **Root cause:** The APD specifies the field exists but defers to the CRM schema for its values. That is reasonable for a purpose document, but the A4 classifier must translate CRM exception codes to the STANDARD/EXCEPTION binary — this mapping is a design decision that belongs in the APD.
- **Fix location:** APD §3 A3 output and §3 A4 description — add: "Exception flag taxonomy (provisional, requires CRM schema confirmation): `DELIVERY_FAILED`, `ROUTE_DIVERTED`, `NOT_YET_DISPATCHED`, `CONSIGNMENT_DAMAGED`, `ADDRESS_UNATTENDED`, `REFUSED_BY_RECIPIENT`. STANDARD classification = no exception flags. Any flag from this list → EXCEPTION. Informational flags (e.g., `SIGNATURE_REQUIRED`, `LARGE_CONSIGNMENT`) are not exception flags and do not trigger ET-02."

---

## Gap 4 — `PENDING_GPS` status handling path not specified for Wave 1

- **What was asked:** A4 can produce three classifications: STANDARD, EXCEPTION, or PENDING_GPS.
- **What got built:** `PENDING_GPS` falls through to A5 (treated as STANDARD) in Wave 1; the flag is preserved in `StatusClassification.pending_gps_flag` for Wave 2 routing. Documented in `output.md` A4.
- **Evidence:** APD §3 A4 defines `PENDING_GPS` as a "flag for Wave 2" but gives no instruction for what happens to a PENDING_GPS case in Wave 1 when GPS is not available. The builder had to make a delegation boundary choice: does the agent draft a standard 4-hour window response, or does it hold the case for human review?
- **Category:** 5 — Delegation Boundary Gap
- **Root cause:** The autonomy matrix (§5) covers STANDARD and EXCEPTION but is silent on PENDING_GPS. In Wave 1, a customer asking for a tighter window than 4 hours receives a 4-hour window response — which may not satisfy them. The agent's appropriate action (draft standard response vs. flag for human to call dispatch) is a human-agent interaction design decision.
- **Fix location:** APD §5 autonomy matrix A4 row — add: "Wave 1 handling of PENDING_GPS: treat as STANDARD; include note in A5 draft: 'Customer has requested a tighter window — standard 4-hour window provided; if customer contacts again, consider manual dispatch check.' Do NOT hold case pending GPS in Wave 1; human agent may choose to call dispatch if priority warrants."

---

## Gap 5 — A8 dispatcher routing target is unspecified

- **What was asked:** A8 routes exception cases to "dispatcher on duty."
- **What got built:** `assigned_to: str = "DISPATCHER_ON_DUTY"` — a placeholder string. No routing mechanism exists. Documented in `output.md` A8 and G5.
- **Evidence:** APD §3 A8 output column says `assigned_to: [handler_id]` without defining what a handler_id is, how it is obtained, or how the notification reaches the dispatcher. APD §8 buildability section mentions: "Notification channel for A8 exception routing: Confirm preferred channel (CRM task? Slack? Internal message system?)" — acknowledging the gap but not resolving it.
- **Category:** 4 — Design Gap
- **Root cause:** The APD correctly flags this as a discovery follow-up but leaves it open. For the build, this means A8 produces an escalation package that goes nowhere — the dispatcher is never actually notified. In production, this is a safety-critical gap: exception cases appear handled (A4 fires ET-02) but no human is alerted.
- **Fix location:** APD §3 A8 output + §8 discovery follow-up #4 — add: "Interim routing mechanism for Wave 1: create a CRM Task assigned to the Dispatcher queue with subject 'Exception: [exception_type] — Order [order_id]'. This assumes Salesforce CRM supports Task creation and a 'Dispatcher' queue exists. Confirm queue name and Task object API access in CRM integration review. Do not deploy A8 in production until routing is confirmed end-to-end."

---

## Gap 6 — A7 narrowing algorithm absent (Wave 2)

- **What was asked:** A7 generates a "narrowed ETA estimate" from GPS data + route data + delivery sequence position.
- **What got built:** `a7_generate_narrowed_eta` raises NotImplementedError. Not just because A6 is blocked — even if A6 were unblocked, A7 has no algorithm to implement. Documented in `output.md` G6.
- **Evidence:** APD §3 A7 output describes the desired output format but is silent on the algorithm. It lists inputs as "GPS record (A6); route data from CRM (A3); delivery sequence position" but does not explain how to convert GPS coordinates + position in route → a 1–2 hour delivery window. This is a non-trivial calculation.
- **Category:** 4 — Design Gap (Wave 2 — acceptable for iteration 1, but must be resolved before Wave 2 can begin)
- **Root cause:** The APD describes the desired outcome ("1–2 hour window instead of 4-hour default") without specifying the calculation. The narrowing logic requires: (a) a map of remaining stops on the route, (b) average time per stop, (c) distance/traffic model. None of these are defined.
- **Fix location:** APD §3 A7 output — add: "Wave 2 algorithm (provisional): count remaining stops before target from route sequence; multiply by average_time_per_stop (confirm with dispatch team; provisional estimate: 8 min/stop). Add to GPS timestamp to derive narrowed window midpoint; ±30 min creates a 1-hour window. Basis statement must include: 'Based on GPS position at [location] at [time]; estimated [N] stops remaining.' This algorithm requires route sequence data from the driver app or CRM — confirm field availability in discovery Q1."

---

## Summary

| Category | Count | Gaps |
|---|---|---|
| 1 — Spec Ambiguity | 3 | Gap 1 (order format), Gap 2 (match_confidence), Gap 3 (exception_flags values) |
| 2 — Builder Misread | 0 | — |
| 3 — Test Problem | 0 | — |
| 4 — Design Gap | 2 | Gap 5 (A8 routing target), Gap 6 (A7 algorithm) |
| 5 — Delegation Boundary Gap | 1 | Gap 4 (PENDING_GPS handling in Wave 1) |

**Key finding:** Zero Category 2 or 3 issues — the builder read the APD faithfully and all tests match stated behavior. The three spec ambiguities (Gaps 1–3) are all in the data contract layer: field formats, field value taxonomies, and field computation methods. Gap 1 is the most dangerous — an incorrect order number regex makes the agent fail on every real inquiry. The single delegation boundary gap (Gap 4) is the classic Week 2 signal: the APD says "flag for Wave 2" without telling the builder what to do with PENDING_GPS cases in Wave 1.
