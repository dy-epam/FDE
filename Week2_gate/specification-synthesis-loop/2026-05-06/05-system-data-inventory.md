# 05 — System / Data Inventory
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Source material: scenario-input.md (artefacts 1–5), 04-agent-purpose-document.md
> Author: ATX Stage 5 synthesis

---

## 1. Dependency Inventory

### System dependencies

| Dep ID | System / data asset | Needed for activity | Availability state | Access path | Data owner | Notes |
|--------|--------------------|--------------------|-------------------|-------------|-----------|-------|
| D1 | Salesforce CRM — read (order status, delivery window, route, driver) | A2, A3, A4, A5, A9 | **Available now** | REST API confirmed [SCENARIO] | Customer Ops / IT | API schema confirmation required before build; standard Salesforce REST API expected |
| D2 | Salesforce CRM — write (case creation, A9 logging) | A9 | **Available now, confirm scope** | REST API write capability (standard Salesforce); depends on licence tier and admin config [ASSUMED] | IT admin | Confirm write permissions for agent service account |
| D3 | Driver App — GPS last-ping, route progress | A6, A7 (Wave 2) | **Blocked — not confirmed** | Assumed internal REST API; in-house iOS/Android app [SCENARIO]; API existence not confirmed | Engineering / IT | **Critical blocker for TC-02 (GPS-narrowed ETA). This is the highest-priority integration gap for Wave 2.** |
| D4 | Driver App — delivery status scan events | A3 (supplementary), A4 | **Blocked — not confirmed** | Same as D3 | Engineering / IT | Would improve A4 classification accuracy for exception detection; Wave 2 consideration |
| D5 | Dispatch Console (Java desktop, Citrix) | TC-08, TC-09 (S3 only — not in scope for ETA agent) | **Not accessible** | No confirmed API surface; Java desktop via Citrix [SCENARIO] | Operations / IT | Not required for ETA agent (S1). Required for S3 dispatch adjustments — API confirmation is discovery Q2. Do not attempt to access from agent software. |
| D6 | Aurum Billing — batch CSV exports | TC-14 (S4 pattern analysis) | **Available with integration work** | Daily CSV files at /exports/aurum/ from 02:00–04:00 GMT [SCENARIO]. File parsing required; no live API. | Finance / IT | Not required for ETA agent. Required for S4 pattern analysis. See §3 for full constraint analysis. |
| D7 | Response template library | A5 | **Available, needs creation** | Internal document; Customer Ops team to author and approve | Customer Ops lead | Templates do not currently exist in structured form [ASSUMED]; must be created and approved before A5 build |
| D8 | CRM delivery status field taxonomy | A4 (classification) | **Available, confirm schema** | Within Salesforce CRM via D1 REST API | IT admin | Field names and valid values for delivery_status must be confirmed from CRM schema before A4 classifier is built |
| D9 | Dispatcher notification channel | A8 (exception routing) | **Available, confirm preferred channel** | CRM task, Slack, internal messaging — channel unconfirmed [ASSUMED] | Customer Ops team lead | Must confirm with dispatcher team: how they want to receive exception alerts |

---

## 2. Access State Summary

| Access state | Dependencies |
|-------------|-------------|
| Available now | D1 (CRM read), D2 (CRM write — confirm scope) |
| Available with integration work | D6 (Aurum batch — file parsing integration), D7 (template library — creation work), D8 (CRM taxonomy — schema review), D9 (notification channel — config) |
| Blocked — not confirmed | D3 (driver app GPS), D4 (driver app delivery events) |
| Not accessible (out of ETA agent scope) | D5 (dispatch console) |

---

## 3. Risk Register

| Risk ID | Dep ID | Risk type | Severity | Description | Mitigation |
|---------|--------|-----------|---------|-------------|-----------|
| R1 | D1 | Reliability | Medium | CRM API returns stale data if delivery status update from dispatch console is delayed | Include data freshness timestamp in every A3 response; human agent checks timestamp before approving response. ET-05 fires if API is unavailable. |
| R2 | D3 | Availability | **High** | Driver app GPS API does not exist or is not accessible to agent services — the entire TC-02 GPS-narrowed ETA feature is blocked | Gate Wave 2 build on explicit API confirmation (discovery Q1). Wave 1 delivers 4-hour window only. Do not build A6/A7 until API is confirmed. Default assumption: blocked. |
| R3 | D3 | Latency | Medium | Driver app GPS last-ping may be >15 minutes stale due to connectivity gaps during route | Flag GPS staleness in response draft (ET-03 fires if >15 min). Human agent decides whether to include GPS estimate. Estimate always includes explicit basis statement with timestamp. |
| R4 | D5 | Compliance | **High** | Any attempt to screen-scrape the dispatch console (Citrix/Java) creates a fragile, unsupported integration — exact pattern as the failed RPA project | Dispatch console is explicitly out of scope for ETA agent. S3 (dispatch adjustments) is HUMAN_ONLY until vendor API is confirmed. No screen-scraping under any circumstances. |
| R5 | D6 | Schema | **High** | Aurum schema changes ~quarterly without notice [SCENARIO]. CSV parsers for batch exports will break on schema change with no advance warning. | Parse files defensively with schema validation; emit schema-mismatch error and alert IT on any unexpected field change. Maintain schema version log. Do not silently parse corrupt/changed files. (Not applicable to ETA agent — ETA agent does not use Aurum.) |
| R6 | D6 | Latency | **High** | Aurum RECON file is T-2 (48h lag). Invoice data is T-1 (24h lag). Any agent claim about billing state is at minimum 24h stale. | All Aurum-derived outputs must include explicit data timestamp and lag warning: "Invoice data as of [date]; reconciliation as of [date]." No agent output represents current billing state. |
| R7 | D2 | Security | Medium | CRM write API for case logging — service account must be scoped to write only case records, not customer financial data or contract terms | CRM service account permissions scoped to minimum required fields; IT admin reviews and approves access scope before production deployment |
| R8 | D7 | Quality | Medium | Response templates authored without Customer Ops team review may contain incorrect information (wrong depot name, wrong contact number, outdated procedures) | Customer Ops team lead reviews and approves all templates before they are activated in A5. Template version tracked in agent pack; review cycle every 30 days. |
| R9 | D1/D8 | Integration | Medium | CRM delivery_status field taxonomy (D8) may not have a clean STANDARD/EXCEPTION mapping — Salesforce custom fields may use inconsistent values across account types | Map all observed delivery_status values from CRM schema review; create explicit allow-list for STANDARD classification in A4; any value not on allow-list defaults to EXCEPTION (safe failure mode) |

---

## 4. Legacy Billing Batch Export Analysis (Aurum Billing)

This section documents the Aurum Billing constraints in full. These constraints are not relevant to the primary ETA agent (S1) but are critical design constraints for any S4 (billing dispute) work, and must be understood by any team working on TC-10 through TC-14.

### 4.1 Export file catalogue [SCENARIO — Artefact 5]

| File | Cadence | Lag | Primary use |
|------|---------|-----|------------|
| APEX_BILL_DAILY_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Invoice header data; AMT_NET, AMT_FUEL_SURCH, AMT_VAT, AMT_GROSS |
| APEX_FUEL_SURCH_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Fuel surcharge line items; FUEL_RATE_TIER, FUEL_PCT, FUEL_AMT; CALC_USER=SYS_BATCH |
| APEX_CREDITS_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Manual credits; APPROVER_ID, AUDIT_REF |
| APEX_RECON_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-2 (24h lag beyond invoice) | Reconciliation against received payments; DISPUTE_OPEN, RESOLVED_CR_APPLIED flags |
| APEX_DISPUTES_OPEN_YYYYMMDD.csv | Daily (02:00–04:00 GMT) | T-1 | Open dispute snapshot; point-in-time, not transactional history |
| APEX_AGED_RECEIVABLES_YYYYMMDD.csv | Weekly (Friday) | T-1 (as of Friday) | Customer ageing buckets; up to 7 days stale mid-week |
| APEX_CUSTOMER_MASTER_YYYYMMDD.csv | Monthly (1st) | T-0 to T-30 | Customer master; ACCT_MGR, CR_LIMIT, CONTRACT_TYPE; up to 31 days stale |

### 4.2 What the agent CAN do with Aurum data

- **Read and parse all 7 export files** to extract historical invoice state, dispute patterns, credit records, and ageing status [SCENARIO]
- **Identify repeat-dispute customers** by joining APEX_DISPUTES_OPEN with APEX_BILL_DAILY via INVOICE_NO (cross-file join is required — no DISPUTE_AMT field in disputes file) [SCENARIO]
- **Detect AUDIT_REF gaps in credits:** join APEX_CREDITS with expected audit records; flag any credit where AUDIT_REF is null or missing from the expected audit log [SCENARIO — the £170 Sandra credit has no AUDIT_REF]
- **Flag fuel surcharge tier anomalies:** APEX_FUEL_SURCH shows FUEL_PCT varies within the same tier (9.37%–12.00% both in T3 on Artefact 5 data); agent can flag invoices where FUEL_PCT appears outside expected tier range for review [SCENARIO]
- **Generate daily dispute summary** for COO/account managers: open dispute count, ageing, repeat customers, escalation recommendations
- **Compute data freshness context:** agent knows RECON is T-2; it must always label any reconciliation-derived state with the date of the underlying file, not the current date

### 4.3 What the agent CANNOT do with Aurum data

- **Modify any invoice, surcharge, or credit in Aurum** — there is no write API. Period. [SCENARIO]
- **Adjust a fuel surcharge on an individual invoice** — fuel surcharges are auto-calculated by SYS_BATCH at invoice generation time; they cannot be adjusted post-generation except via a manual ticket to Aurum support (48h turnaround) [SCENARIO — Artefact 2]
- **Apply or reverse a goodwill credit** — credits require a manual Aurum support ticket or the manual override that Sandra used (which bypasses the AUDIT_REF requirement). Neither is an agent action [SCENARIO]
- **Access real-time billing state** — the most recent invoice data is T-1 (last night's batch). The most recent reconciliation state is T-2 (two nights ago). There is no real-time billing API. [SCENARIO]
- **Query invoice state within 24 hours of invoice generation** — a dispute raised on the same day as the invoice will not appear in Aurum batch data until the following morning's export
- **Detect schema changes proactively** — Aurum schema changes ~quarterly without notice [SCENARIO]; the agent must detect changes defensively at parse time, not in advance

### 4.4 Structural implication for S4 automation ceiling

The combination of read-only batch access, 24–48h data lag, and 48h modification turnaround means:

- Billing dispute resolution (TC-11, TC-12, TC-13) cannot be automated above HUMAN_LED_WITH_AGENT_SUPPORT — the agent can prepare the case, but a human must take every action that changes billing state.
- Goodwill credit application (TC-13) is HUMAN_ONLY with no path to automation without Aurum replacement or a write API.
- The existing unaudited credit workaround (Sandra's £170, no AUDIT_REF) represents a governance risk that the agent can detect (by scanning APEX_CREDITS for missing AUDIT_REF) but cannot fix by itself.
- Any claim about "resolving billing disputes with AI" in this environment means "AI helps prepare the case and detect patterns" — not "AI resolves disputes." The CEO's reference to a competitor saving £1.2M annualised likely assumes a modern billing system with real-time API access, not a 2008 Oracle batch system.

---

## 5. Gap-to-Action Plan

| Gap ID | Gap description | Impacted activities | Proposed action | Owner | Priority |
|--------|----------------|--------------------|-----------------|----|---------|
| G1 | Driver app GPS API existence and spec unconfirmed | A6, A7 (Wave 2) | Discovery Q1: ask Sarah Whitmore if driver app exposes real-time GPS via internal REST API; if yes, engage Engineering for endpoint spec and auth mechanism | Engineering lead | **Critical (Wave 2 blocker)** |
| G2 | CRM delivery_status field taxonomy and valid values unconfirmed | A4 classifier | IT admin to run CRM schema export; identify all values for delivery_status field and map to STANDARD / EXCEPTION classification | IT admin | High (Wave 1 prerequisite) |
| G3 | CRM write API scope for case logging (A9) | A9 | IT admin to confirm write permissions for agent service account; scope to minimum required fields | IT admin | High (Wave 1 prerequisite) |
| G4 | Response template library does not exist | A5 | Customer Ops team lead to author and approve set of response templates (in-transit, scheduled, exception routing acknowledgement); review cycle every 30 days | Customer Ops lead | High (Wave 1 prerequisite) |
| G5 | Exception routing notification channel for A8 unconfirmed | A8 | Customer Ops team lead + dispatcher to confirm preferred notification channel (CRM task vs. messaging system) | Dispatcher team lead | Medium (Wave 1 prerequisite) |
| G6 | Dispatch console API surface completely unconfirmed — S3 HUMAN_ONLY pending | TC-08, TC-09 | Discovery Q2: ask Sarah Whitmore about dispatch console vendor; contact vendor to confirm API availability or lack thereof | IT lead | High (S3 scope gate) |
| G7 | Credit authority levels not formally documented — TC-13 HUMAN_ONLY pending policy definition | TC-13 | Discovery Q3: ask Sarah Whitmore who can apply credits and at what threshold; formalise in policy before any S4 resolution automation is designed | COO + Finance | High (S4 governance gate) |
| G8 | §4.3 (damaged consignments) blank in SOP — TC-06 HUMAN_ONLY pending policy definition | TC-06 | Discovery Q4: ask Sarah Whitmore why §4.3 was never completed; identify decision authority; complete policy before any S2 damage-exception automation | COO + Ops | High (S2 governance gate) |
| G9 | Sandra's dual ACCT_MGR + dispute handler role not reviewed by COO | TC-11, TC-13 | Discovery Q6: ask Sarah Whitmore if this role structure is known and intentional; if not, flag as governance gap requiring remediation | COO | Medium (governance risk) |
| G10 | Aurum schema change detection — no advance notice mechanism | TC-14 | Implement defensive schema validation on all 7 Aurum CSV parsers; log schema mismatch as incident; alert IT and Finance on any schema change detected | Engineering / IT | High (operational reliability) |

---

## 6. Assumptions and Confidence

| Assumption | Tag | Confidence | Validation action |
|-----------|-----|-----------|-------------------|
| Salesforce CRM REST API allows read access to order, route, driver, and delivery window fields | [SCENARIO] | High — REST APIs stated as available | CRM API schema review; confirm field names and access scope |
| Salesforce CRM REST API allows write access for case logging | [ASSUMED] | Medium — standard Salesforce capability but depends on licence tier and admin config | IT admin to confirm write scope for agent service account |
| Driver app is in-house iOS/Android with an internal REST API that can be queried by server-side agent | [INFERRED] | Medium — in-house app suggests internal API exists; but architecture is not confirmed | Discovery Q1 — highest priority unknown |
| Dispatch console (Java/Citrix) has no REST API accessible by external agent software | [INFERRED] | Medium — "limited API surface" stated; actual vendor API status unconfirmed | Discovery Q2 |
| Aurum exports land at /exports/aurum/ daily between 02:00–04:00 GMT reliably | [SCENARIO] | High — stated in scenario brief | Confirm with IT the actual reliability record of the export job; any frequent failures would affect TC-14 utility |
| Aurum APEX_CREDITS AUDIT_REF field is intended to be mandatory but is not enforced | [SCENARIO] | High — Sandra's £170 credit has no AUDIT_REF; the field exists in schema but the credit was applied without it | No validation needed — direct evidence; recommend audit of all credits with null AUDIT_REF |
| The 2024 chatbot failure was due to poor customer experience design, not fundamental technical limitations | [INFERRED] | Medium — stated that customers hated it; reason is not specified | Discovery Q5 — understanding the failure mode is critical to not repeating it |
| The RPA billing reconciliation failure was caused by Aurum schema changes breaking the parser | [INFERRED] | High — scenario states "broke whenever Aurum's schema changed"; consistent with quarterly schema changes | Discovery Q5 — confirm root cause; design Aurum integration to be schema-change resilient |
