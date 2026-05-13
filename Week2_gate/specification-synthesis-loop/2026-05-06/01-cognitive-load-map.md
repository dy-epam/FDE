# 01 — Cognitive Load Map
# Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Source material: scenario-input.md (artefacts 1–5, analytical observations)
> Author: ATX Stage 1 synthesis

---

## 1. Scenario Framing

- **Scenario ID/name:** G2 — Apex Distribution Customer Operations
- **Organisation:** Apex Distribution Ltd, Birmingham, UK. Regional carrier, Midlands/South/East England. 800 employees, 180 vehicles, ~3,500 deliveries/day (B2B and DTC).
- **Function in scope:** 35-person Customer Operations team. Four interlocking work streams.
- **Scope note:** This map covers Customer Operations agent work only. Transport planning, driver management, and warehouse operations are out of scope.
- **Critical context:** COO (Sarah Whitmore) wants to introduce AI after two prior failed automation projects — a 2024 customer chatbot and an RPA billing reconciliation project. The design must account for stakeholder scepticism and a broken prior experience with automation. [SCENARIO]

---

## 2. Work Streams (exactly 4)

| ID | Stream name | Volume/day | Avg time/case | Annual burden (hrs) | Primary character |
|----|-------------|-----------|--------------|---------------------|-------------------|
| S1 | ETA inquiries | ~400 | 4 min | ~4,267 hrs | High volume; mostly lookup-and-respond; GPS gap is structural constraint |
| S2 | Delivery exceptions | ~180 | 12 min | ~7,200 hrs | High judgment; dispatcher discretion; SOP critically stale |
| S3 | Dispatch adjustments | ~90 | 18 min | ~5,400 hrs | Tight time pressure; safety-consequential routing decisions |
| S4 | Billing disputes | ~60 | 28 min | ~5,600 hrs | Lowest volume; highest complexity; Aurum constraint is structural blocker |

**Annual burden total [SCENARIO]:** ~22,467 hrs across 35-person team.

---

## 3. Deep Decomposition — S1: ETA Inquiries

### 3.1 Jobs to Be Done (S1)

1. **Locate the order and confirm it is active and on a route** — retrieve shipment record from CRM, confirm route assignment, confirm driver assignment.
2. **Return a delivery window to the customer** — system shows a 4-hour window (e.g., 13:00–17:00); this is the default available data. [SCENARIO — Artefact 3]
3. **Narrow the window using real-time GPS signal where available** — driver app holds GPS data, but it is not currently piped to CRM; agent must manually call dispatch to bridge the gap. [SCENARIO — Artefact 3]
4. **Handle edge cases** — order not yet out for delivery, route diverted, driver has not reached the relevant cluster, delivery already attempted and failed.
5. **Communicate the response clearly and close the case** — SMS, email, or phone depending on channel.

### 3.2 S1 Micro-Tasks Table

| Step | Micro-task | Cognitive dimension | Zone | Breakpoint risk | Evidence tag |
|------|------------|---------------------|------|-----------------|--------------|
| S1-1 | Receive ETA request; identify order number from customer message | Pattern recognition; data extraction | Routine | Low — order number usually explicit | [SCENARIO] |
| S1-2 | Look up order in CRM by order number or customer ID | System lookup; navigation | Routine | Low — CRM has REST API; deterministic result | [SCENARIO] |
| S1-3 | Confirm route and driver assignment from CRM record | Data retrieval; status check | Routine | Low for standard in-progress deliveries | [SCENARIO] |
| S1-4 | Read system-generated 4-hour delivery window | Data display reading | Routine | Low — window is system-generated | [SCENARIO] |
| S1-5 | Assess whether customer needs a tighter ETA | Customer service judgment; request parsing | Gray zone | Medium — customer explicitly asked for "more specific" in Artefact 3 | [SCENARIO] |
| S1-6 | Manually call dispatch desk to get GPS last-ping location for tighter ETA | Interruption; cross-system bridging; verbal information gathering | Gray zone | High — creates 5-min delay; depends on dispatch desk availability; GPS data exists in driver app but is not piped to CRM [SCENARIO] | [SCENARIO] |
| S1-7 | Translate GPS location + route progress into an estimated time window | Spatial reasoning; route knowledge | Gray zone | Medium — requires familiarity with routes; answer is an estimate not a confirmed time | [INFERRED] |
| S1-8 | Compose and send response to customer | Communication; channel management | Routine | Low for standard cases | [INFERRED] |
| S1-9 | Handle exceptions: order not dispatched / delivery failed / route reassigned | Exception classification; multi-system check | Judgment | High — requires cross-referencing dispatch console and CRM; outcome variable | [INFERRED] |
| S1-10 | Log case resolution in CRM | Data entry; case management | Routine | Low | [ASSUMED] |

**Zone key:** Routine = rule-governed, low variability; Gray zone = case-by-case interpretation, judgment helpful; Judgment = expert/discretionary decision required.

### 3.3 S1 Lived vs. Documented Mismatch

- **Documented process [ASSUMED]:** CRM lookup → read system window → respond. The assumed documented process treats this as a single-step lookup.
- **Lived reality [SCENARIO]:** Agent must manually call the dispatch desk to get a tighter ETA because GPS data is not surfaced to CRM. This adds a 5-minute phone call step (Artefact 3: agent tells customer "One moment, checking with dispatch" then calls back 5 minutes later with GPS location data).
- **Gap S1-A:** GPS data exists in the driver app but is not integrated into the CRM. Every ETA inquiry that requests a tighter window requires a manual inter-system phone bridge. This is the primary automation opportunity and the primary technical blocker for the ETA agent. [SCENARIO]
- **Gap S1-B:** The system provides a 4-hour window, which customers perceive as insufficient (Artefact 3). The lived expectation is that agents will narrow the window on request, but the tools do not support this natively. [SCENARIO]
- **Gap S1-C:** No documented handling procedure for ETA exceptions (failed deliveries, route diversions) was found in the SOP fragment provided. Agents handle these using experience rather than procedure. [INFERRED]

---

## 4. Deep Decomposition — S2: Delivery Exceptions

### 4.1 Jobs to Be Done (S2)

1. **Receive and classify the exception** — refused delivery, damaged consignment, missed window, unattended address, driver issue. Artefact 1 is a refused delivery + potential damage. [SCENARIO]
2. **Gather evidence from driver or site** — driver voicemail (Artefact 1) is the primary evidence channel; agent must assess whether the described situation is sufficient to make a decision.
3. **Apply the relevant SOP rule** — S2 is supposed to run by SOP v2.3, but the SOP is critically stale: it references DispatchHub (retired October 2024) and §4.3 (damaged consignments) is literally blank. [SCENARIO — Artefact 4]
4. **Exercise dispatcher discretion** — most decisions in this stream are made by dispatcher judgment, not SOP rules, because the rules are either absent or refer to a decommissioned system.
5. **Direct the driver to take an action** — return to depot, hold, re-attempt, wait for site manager, escalate to duty manager.
6. **Coordinate with Aurum/billing where consignment damage creates a billing consequence** — damaged consignments that result in disputed invoices cross over into S4 (Hayes & Sons is the live example in Artefacts 1+2). [SCENARIO]
7. **Document the outcome** — outcome must be recorded; the mechanism for this is unclear given SOP references a retired system. [INFERRED]

### 4.2 S2 Micro-Tasks Table

| Step | Micro-task | Cognitive dimension | Zone | Breakpoint risk | Evidence tag |
|------|------------|---------------------|------|-----------------|--------------|
| S2-1 | Receive exception notification (voicemail, app alert, email) | Intake; triage | Routine | Low | [SCENARIO] |
| S2-2 | Identify exception type: refused, damaged, unattended, missed window, driver issue | Classification; schema matching | Routine | Low for standard types; medium for compound cases (Artefact 1 is refused + potential damage simultaneously) | [SCENARIO] |
| S2-3 | Look up consignment in CRM/dispatch console: account, value, route, delivery history | Multi-system lookup; cross-reference | Routine | Medium — dispatch console is Java/Citrix with limited API; may require multiple system switches | [SCENARIO] |
| S2-4 | Check consignment value — is it above £500 high-value threshold requiring Duty Manager escalation? | Rule application; value lookup | Routine | Low if value is in CRM; medium if value only in Aurum batch | [SCENARIO — SOP 4.2] |
| S2-5 | Attempt to apply SOP rule — locate correct SOP section | Documentation lookup | Routine | **HIGH — SOP references decommissioned DispatchHub; §4.3 is blank; damaged consignment rule does not exist [SCENARIO — Artefact 4]** | [SCENARIO] |
| S2-6 | Fall back to dispatcher discretion where SOP is absent or stale | Expert judgment; experience-based decision | Judgment | High — outcomes depend entirely on who is handling; no documented standard for damage decisions | [SCENARIO/INFERRED] |
| S2-7 | Call back driver with decision | Communication; decision transmission | Routine | Low once decision is made; medium if driver has already left hold position | [SCENARIO] |
| S2-8 | For high-value or complex cases: escalate to Duty Manager | Escalation routing; communication | Gray zone | Medium — escalation path requires Duty Manager availability; unclear if documented | [SCENARIO — SOP 4.2] |
| S2-9 | For damaged consignments: initiate damage claim process and flag for billing consequence | Cross-stream coordination; damage documentation | Judgment | High — §4.3 is blank; no defined process; links to billing dispute (S4) if surcharge was applied | [SCENARIO — Artefact 4] |
| S2-10 | Document exception outcome and action taken | Data entry; record keeping | Routine | Medium — recording mechanism unclear since DispatchHub retired | [INFERRED] |

### 4.3 S2 Lived vs. Documented Mismatch

- **Documented process [SCENARIO]:** SOP v2.3 (Oct 2023) describes refused delivery handling via DispatchHub (§4.2). Damaged consignments (§4.3) is explicitly marked "TBD pending review of insurance protocol."
- **Lived reality [SCENARIO]:** DispatchHub was retired in October 2024 and replaced with the current Driver App. The SOP has not been updated in 18 months. Every SOP step that references DispatchHub is defunct. The real process runs via Driver App for driver communication and the dispatch console for routing decisions — but neither of these is documented in the SOP.
- **Gap S2-A — Critical:** The SOP references a decommissioned system (DispatchHub retired Oct 2024). Real exception handling runs via Driver App + dispatch console. The entire documented process is stale. Any agent design that relies on the SOP as a source of truth for exception handling rules is relying on fiction. [SCENARIO — Artefact 4, Coach footnote]
- **Gap S2-B — Critical:** §4.3 Damaged consignments has never been formally defined ("TBD pending review of insurance protocol"). This covers one of the most common and commercially consequential exception types (the Hayes & Sons case spans both Artefact 1 and Artefact 2). The entire damaged-goods workflow is improvised and undocumented. [SCENARIO — Artefact 4]
- **Gap S2-C:** Lived exception decisions are made by "dispatcher discretion" (scenario brief). This means the decision logic is in the heads of experienced dispatchers, not in any system or document. Automating S2 requires first externalising the decision rules — a policy/process definition task, not just a technical one. [SCENARIO/INFERRED]
- **Gap S2-D:** The cross-stream link between damaged consignments (S2) and billing disputes (S4) is unmanaged. Artefact 1 (Mark Petrov/Stein-Allen, leaning pallet) and Artefacts 2+5 (Hayes & Sons, fuel surcharge on damaged delivery) are the same pattern: a delivery exception generates a disputed billing charge. No documented handoff process between S2 and S4 exists. [SCENARIO/INFERRED]

---

## 5. Stream Summaries — S3 and S4

### S3: Dispatch Adjustments — Summary

- **Volume/character [SCENARIO]:** ~90/day, avg 18 min/case. Mid-route changes — additional pickups, diversions, driver swaps. Tight time pressure.
- **Cognitive demand:** Very high. Decisions are time-critical (driver is parked; route delays cascade), safety-consequential (driver hours, vehicle load, safe driving), and require real-time knowledge of route state, traffic, driver capacity, and depot rules.
- **Key dependency constraint:** Dispatch console is a Java desktop application deployed via Citrix — essentially a non-programmable system with no confirmed API surface. All dispatch adjustments are currently made via the console by a human. Automating this stream requires either a vendor API (unconfirmed) or screen-scraping (fragile). [SCENARIO/INFERRED]
- **SOP status:** Not addressed in the SOP fragment provided. Given the SOP is 18 months stale for S2, the same staleness likely applies to S3. [INFERRED]
- **Key pause points:**
  - Diversion requires checking driver hours compliance (regulatory constraint) [INFERRED]
  - Driver swap requires assessing available drivers and vehicle assignment [INFERRED]
  - Additional pickup may exceed vehicle capacity or conflict with existing route commitments [INFERRED]
- **Codifiability signal:** Low. Every dispatch adjustment is a real-time, multi-variable optimisation problem with safety and regulatory consequences. Dispatcher judgment is the current control mechanism.
- **Breakpoint:** BP-4 (time-critical dispatch decision with safety/regulatory dimension requiring human dispatcher throughout).

### S4: Billing Disputes — Summary

- **Volume/character [SCENARIO]:** ~60/day, avg 28 min/case. Customer disputes a charge — fuel surcharge, redelivery fee, dimensional weight calculation.
- **Cognitive demand:** High. Requires understanding of billing rules (Aurum surcharge tier logic), customer history, damage/delivery status, and credit authority.
- **Critical structural constraint:** Aurum Billing is a batch-only Oracle system with no real-time API, no webhook, and no write capability from any agent interface. Fuel surcharges cannot be adjusted post-generation except via a manual ticket to Aurum support (48h turnaround). Agents work around this by applying goodwill credits instead of adjusting surcharges — an undocumented workaround that bypasses the audit trail. [SCENARIO — Artefacts 2, 5]
- **Governance gap:** Sandra (U-0089) is the ACCT_MGR for Hayes & Sons and Severn Wholesale AND the handler of their billing disputes. She applies goodwill credits to accounts she manages. The £170 credit from Artefact 2 has no AUDIT_REF in APEX_CREDITS — it was applied via manual override without an audit record. [SCENARIO — Artefact 5]
- **Key pause points:**
  - Fuel surcharge dispute: Aurum cannot adjust; agent must decide on goodwill credit workaround; no documented authority level for this decision [SCENARIO]
  - Cross-stream damage link: dispute is downstream of a delivery exception that may not have been properly documented [SCENARIO]
  - Recurring pattern: C-04451 (Hayes & Sons) has 3 open disputes including 2x FUEL_SURCH_DAMAGE — pattern detection requires cross-file Aurum join [SCENARIO — Artefact 5]
- **Codifiability signal:** Low for dispute resolution (requires judgment, credit authority, Aurum constraint navigation). Medium for dispute pattern identification (deterministic cross-file analysis from batch exports is feasible). The agent can support analysis but cannot execute resolution.
- **Breakpoint:** BP-5 (billing dispute requires Aurum workaround that has no documented authority level or audit requirement).

---

## 6. Breakpoint Inventory

| BP ID | Stream | Trigger | Operational impact | Candidate mitigation |
|-------|--------|---------|-------------------|----------------------|
| BP-1 | S1 | Customer requests tighter ETA window; GPS data exists in driver app but is not in CRM | Agent must make manual phone call to dispatch, adding 5-min delay; customer receives estimate not confirmed time | Integrate driver app GPS feed into CRM (system integration work); agent queries GPS directly; confirmed ETA narrowed to ~1h window |
| BP-2 | S1 | Exception case: delivery already failed, route diverted, or order not yet dispatched | Standard ETA lookup returns stale or incorrect status; agent must cross-reference dispatch console | Agent checks CRM delivery status field first; routes to exception handler if status is non-standard; escalates to dispatcher if confirmation needed |
| BP-3 | S2 | SOP references DispatchHub (retired Oct 2024) — agent or human attempts to follow documented procedure | Process step is defunct; real process runs on different systems; agent following SOP would take wrong action | Do not use SOP as executable ruleset; externalise current lived process from dispatcher experience before any S2 automation; SOP update is pre-requisite |
| BP-4 | S2/S3 | §4.3 Damaged consignments is blank in SOP; no decision authority documented | All damaged-goods decisions are improvised; agent has no rule to apply; dispatcher discretion is the only control | Policy definition required before any automation; interim: escalate all damaged-consignment cases to duty dispatcher; document decisions to build empirical rule base |
| BP-5 | S4 | Fuel surcharge dispute: Aurum cannot adjust surcharge post-generation; agent must apply goodwill credit workaround | Workaround is undocumented, unapproved, and unaudited; Sandra's £170 credit has no AUDIT_REF [SCENARIO]; no defined credit authority level | Define credit authority levels; require AUDIT_REF for all credits; governance check on Sandra's dual role (ACCT_MGR + dispute handler for same accounts) |
| BP-6 | S4 | Recurring dispute pattern: same customer (C-04451) has 3 open disputes including 2x FUEL_SURCH_DAMAGE | Pattern is visible in Aurum batch data but requires cross-file join; no current alert or escalation trigger | Agent reads APEX_DISPUTES_OPEN + APEX_BILL_DAILY daily batch; flags repeat-dispute customers; surfaces to account manager and COO |
| BP-7 | S2/S4 | Cross-stream handoff: delivery exception (S2) generates a billing consequence (S4) with no documented handoff process | Exception is handled by dispatcher; billing team handles dispute separately; neither team knows what the other documented | Define exception-to-billing handoff protocol; exception case number should auto-link to subsequent dispute case in CRM |
| BP-8 | S3 | Dispatch adjustment requires real-time dispatch console access; console is Java/Citrix with no confirmed API | Any agent attempting to support S3 must either screen-scrape (fragile) or wait for vendor API (unconfirmed) | Confirm dispatch console vendor API availability; if unavailable, S3 remains human-only; agent role limited to information surfacing pre-decision |

---

## 7. Assumptions and Confidence Notes

| Claim | Tag | Confidence | Validation action |
|-------|-----|-----------|-------------------|
| Volume/time figures (400/day ETA, 180/day exceptions, etc.) | [SCENARIO] | High — stated in brief | Confirm with Sarah Whitmore; ask for actual logged volumes over 90-day period |
| GPS data exists in driver app in real-time | [SCENARIO] | High — stated in brief and Artefact 3 confirms agent had to call dispatch to get GPS info | Confirm driver app API exposes real-time GPS via internal REST API |
| Driver app has an internal REST API (not just end-user facing) | [INFERRED] | Medium — described as in-house iOS/Android; API assumed to exist but not confirmed | Q1 in discovery questions: confirm API existence and endpoint spec |
| Dispatch console is genuinely API-less (screen-scrape or vendor API needed) | [INFERRED] | Medium — "limited API surface" stated in brief; not zero | Q2 in discovery: confirm dispatch console vendor API status |
| SOP v2.3 has not been updated since October 2023 | [SCENARIO] | High — stated in Artefact 4 coach footnote | No validation needed; direct artefact evidence |
| DispatchHub was retired October 2024 | [SCENARIO] | High — stated in Artefact 4 coach footnote | No validation needed |
| §4.3 Damaged consignments has never been formally defined | [SCENARIO] | High — artefact shows "TBD pending review of insurance protocol" | Ask Sarah Whitmore: Q4 in discovery questions |
| Sandra's goodwill credit bypass (£170, no AUDIT_REF) is not a one-off | [INFERRED] | Medium — one confirmed case; pattern implied by dual GOODWILL credits in APEX_CREDITS for U-0089 | Cross-reference all APEX_CREDITS records without AUDIT_REF; ask Sarah if this is known |
| Sandra's role conflict (ACCT_MGR + dispute handler for same accounts) is a governance concern | [INFERRED] | High — APEX_CUSTOMER_MASTER confirms U-0089 as ACCT_MGR for C-04451 and C-07334; APEX_DISPUTES_OPEN confirms same accounts assigned to Sandra | Q6 in discovery questions |
| Annual hrs figures are calculated as volume × time × 250 working days | [INFERRED] | Medium — working-day assumption; sick days/part-time not accounted for | Verify with HR/operations baseline |
