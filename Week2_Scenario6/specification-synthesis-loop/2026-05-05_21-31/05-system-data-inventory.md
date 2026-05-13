# 05 — System/Data Inventory
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Source material: enriched_scenarios.md (Scenario 6), discovery-session-result.md, files 01–04
> Author: ATX Stage 5 synthesis

---

## 1. Dependency Inventory

| Dep ID | System/Data asset | Needed for activity | Availability state | Access path | Owner |
|--------|------------------|--------------------|--------------------|-------------|-------|
| D1 | ScholarOne (Clarivate) — manuscript workflow system | A1 (ingest + claim extraction), A7 (pack delivery), A9 (audit trail write), all workflow state reads/writes | Available — publisher has ScholarOne subscription; REST APIs confirmed available per discovery. **Schema/field dictionary unconfirmed (U-01 — high blocking)** | REST API via publisher IT; OAuth credentials required; full-text access endpoint unconfirmed | Publisher IT; Clarivate support for API documentation |
| D2 | Crossref — reference metadata + citation lookup | A2 (reference verification), A3 (proximity map inputs), A6 (venue metadata for optics flags) | Available — public API, no auth required; rate limits apply (polite API: 1 req/sec with email header) | `https://api.crossref.org/works/{doi}`; polite API with `mailto` header; Crossref member metadata API for enhanced coverage | Crossref (public); JASI member status with Crossref unconfirmed — member status improves coverage and rate limits [ASSUMED] |
| D3 | iThenticate — similarity analysis | S4 activities (C-08, C-09); indirectly relevant to A9 audit trail where override decisions reference iThenticate reports | Available — confirmed integrated with ScholarOne per scenario brief. **API/export format for programmatic access unconfirmed** | iThenticate reports accessible via ScholarOne integration; whether reports are downloadable as structured data (JSON/XML) or PDF-only is unconfirmed [ASSUMED] | Publisher IT; Turnitin (iThenticate parent) for API documentation |
| D4 | AE Tracker (Excel) — assignment and capacity data | C-10 (workload visibility + reroute recommendation) | Unavailable to agent — confirmed personal/shadow artefact; no API; governance status unconfirmed (U-04) | Eleanor's private spreadsheet; no integration path confirmed. **Requires Eleanor's explicit governance authorization before any agent read is permitted** | Prof. Eleanor Whittaker (EiC) — personal ownership confirmed by artefact 6.2 |
| D5 | Scope/novelty policy documents — editorial policy text | A4 (novelty signal flag vocabulary), A8 (rationale template language stubs), S1 scope taxonomy | Unavailable in digital form — existence as a written document unconfirmed [ASSUMED]; editorial practice may be entirely tacit | No digital system confirmed; may exist as PDF/Word document shared informally; may not exist at all | Prof. Eleanor Whittaker (EiC); editorial board |
| D6 | Audit log store — write destination for decision trails | A9 (immutable audit record write) | Unavailable — does not currently exist as a structured system; must be designed and built or an existing store identified [ASSUMED] | Could be: ScholarOne workflow notes field (if writable and queryable), external database, SharePoint/OneDrive document store, or dedicated audit service | To be determined in discovery; likely publisher IT or new build |
| D7 | Society publisher billing/subscription system — APC/subscription payment state | Intersects agent data path only if APC payment status gates ScholarOne submission workflow state (see section 3 below) | Unknown — system exists; integration with ScholarOne submission workflow unconfirmed | Unknown; likely legacy batch-export system (see section 3) | Society publisher finance/IT |

---

## 2. Risk Register

| Risk ID | Dep ID | Risk type | Severity | Description | Mitigation |
|---------|--------|-----------|----------|-------------|-----------|
| R1 | D1 | **Schema/access blocker** | Critical | ScholarOne REST API schema is unconfirmed (U-01). If full-text read is unavailable or field names differ from assumed, A1 (claim extraction) and all downstream activities (A3, A4, A5, A6, A7) are unbuildable until schema is confirmed. This is the single highest-priority technical blocker. | **Action required before Wave 2 build commitment:** Complete action pack A (ScholarOne API audit). Engage publisher IT + Clarivate to obtain API field dictionary. Do not build A1 against assumed schema. |
| R2 | D1 | **Write-back availability** | High | ScholarOne API write-back capability (needed for A9 audit trail and pack delivery notification) may be restricted to specific workflow states or require publisher IT configuration. If write-back is unavailable, A9 logging must use an external store, increasing build complexity. | Request explicit confirmation of write-back API capability in discovery action pack A. Design A9 with dual-path: ScholarOne native write if available, external store as fallback. |
| R3 | D3 | **iThenticate data accessibility** | High | iThenticate reports are integrated with ScholarOne but if reports are PDF-only (no structured data export), C-08 similarity evidence packaging cannot be automated — it requires manual extraction from PDF. API/export format unconfirmed. | Request iThenticate API/export documentation from publisher IT. If structured export is unavailable, C-08 scope must be downgraded to "PDF report surfacing" only, not structured evidence packaging. |
| R4 | D4 | **AE Tracker governance** | High | AE Tracker is a private shadow artefact. If Eleanor does not authorize agent read access (discovery Q7), C-10 (workload visibility) cannot be built at all. Additionally, if the Tracker contains informal decisions ("don't tell anyone" per artefact 6.2), unauthorized agent reads could expose coordination that was intended to remain informal. | Gate C-10 on explicit Eleanor authorization. Do not assume access. Until Q7 is answered affirmatively, C-10 is classified as blocked. |
| R5 | D5 | **Policy vacuum for novelty language** | High | If no written novelty threshold language exists (U-02), A8 rationale templates cannot include any novelty-specific framing without risk of introducing an unvalidated standard. Agent-generated language in rejection letters without approved vocabulary creates legal and reputational exposure. | Discovery Q3 must confirm whether approved language exists. If none exists, A8 must be limited to structural templates (blank fields only, no language stubs) until editorial board approves vocabulary. |
| R6 | D6 | **Audit log store does not exist** | High | No structured audit store is confirmed. If A9 writes to ScholarOne workflow notes (an informal workaround), those notes may not be queryable in aggregate, making K6 (audit trail completeness) unmeasurable. If the store must be built from scratch, this is a significant additional build scope. | Determine audit store design in discovery Q8 session. Options: (a) ScholarOne workflow notes if queryable via API; (b) publisher SharePoint/OneDrive structured document library; (c) new microservice. Do not proceed to Wave 2 build without audit store design confirmed. |
| R7 | D2 | **Crossref coverage gaps** | Medium | Crossref coverage is strong for major journals but incomplete for conference proceedings, preprints, and some regional or society journals. For JASI submissions in niche industrial statistics sub-domains, coverage may be <60% for some reference lists, producing incomplete proximity maps. | Surface coverage rate as explicit metric in every evidence pack (K5). Define minimum acceptable coverage threshold with Eleanor (discovery Q3/Q6). If coverage below threshold, AE must perform manual literature check before relying on A3 proximity map. |
| R8 | D7 | **Billing state intersects submission workflow** | Medium | If publisher billing system gates ScholarOne access (e.g., APC payment required before full-text available to agent), A1 ingestion could fail silently for APC-gated submissions. See section 3 below. | Resolve through billing system analysis (section 3). |

---

## 3. Legacy Billing Batch Export Analysis

### Context

JASI is published by a small Edinburgh society publisher. Society publishers of this scale typically operate legacy billing and subscription management systems — often custom-built or early-generation commercial platforms (e.g., HighWire, Ingenta, Scholarly iQ, or bespoke MS Access / SQL Server systems) — that produce batch exports rather than real-time API calls. The intersection between this billing system and the agent's data access path requires an explicit determination.

### Current export format

**Status: Unknown — not confirmed in scenario brief or discovery session [ASSUMED].**

Based on typical society publisher infrastructure patterns, the billing system likely produces batch exports in one or more of: CSV/TSV flat file, XML (ONIX or proprietary), or PDF invoice/statement. Real-time API integration is unlikely for a system of this scale. [INFERRED]

### Frequency and latency

**Status: Unknown [ASSUMED].** Batch exports from society publisher billing systems typically run daily or weekly. For APC (Article Processing Charge) submissions, payment confirmation may lag manuscript submission by days or weeks. This creates a potential latency gap: a manuscript may be in the ScholarOne queue and available for S3 desk-review processing before APC payment is confirmed in the billing system.

### Data completeness limitations

If the billing system is the authoritative record for APC payment status, and if APC payment gates full-text release to the agent, the following limitations apply:
- Submissions awaiting APC confirmation would be invisible to the agent until payment confirmed, creating a non-obvious queue gap.
- Batch export latency (daily/weekly) means agent could operate on stale billing state.
- Subscription-model submissions (where the publisher society's institutional member subscription covers APC) may not appear in the billing export at all, creating inconsistent coverage.

### Whether billing state intersects agent data access path

**Explicit determination:** This question requires a specific answer from publisher IT. The key question is: **does ScholarOne gate full-text manuscript access (the input required for A1 claim extraction) on any payment or billing state?**

Two scenarios:
1. **ScholarOne does NOT gate full-text on billing state:** Billing system is completely out of scope for the agent. All submitted manuscripts are available for A1 ingestion regardless of APC payment status. This is the more common configuration for desk-review workflows. [INFERRED as likely]
2. **ScholarOne DOES gate full-text on billing state:** Agent must be able to read billing state (or ScholarOne must surface payment status as a field) to know whether to proceed with A1. This would require a billing integration, adding build scope.

### Operational workaround (if billing gates access)

If billing state does gate full-text access and no integration is feasible in the near term, the workaround is: agent checks ScholarOne submission status field for a "full-text-available" flag before attempting A1. If flag is absent, agent places submission in a pending queue and retries after 24 hours. EA monitors pending queue to catch billing-stall submissions.

### Proposed integration path or explicit exclusion decision

**Explicit determination: OUT OF SCOPE for the JASI Novelty Evidence Agent pilot.**

**Rationale:** 
- The billing system intersects the agent's data path only if ScholarOne gates full-text access on payment state. This is unconfirmed but unlikely for a desk-review workflow (desk review is editorial, not financial).
- Even if billing state is relevant, the resolution is an ScholarOne configuration question (does the full-text API endpoint respect billing gates?), not a billing system integration.
- Building a direct integration with the society publisher's legacy billing system is disproportionate to the pilot's scope and would add significant technical risk and timeline.
- The correct action is to confirm with publisher IT whether ScholarOne API full-text access is gated on billing state (see Gap G4 below). If confirmed NOT gated, billing system is permanently out of scope. If confirmed gated, the response is an ScholarOne configuration fix, not a billing integration.

---

## 4. Gap-to-Action Plan

| Gap ID | Gap | Impacted artifact section | Proposed action | Owner | Target date |
|--------|-----|--------------------------|----------------|-------|------------|
| G1 | ScholarOne API schema unconfirmed (U-01) — field dictionary unavailable; full-text read endpoint unconfirmed | File 04 §8 (A1 buildability); File 04 KPIs K1, K2; File 04 Failure modes F1, F5 | Action pack A: request ScholarOne API field dictionary from publisher IT; test full-text read endpoint; document available write-back fields | Editorial Assistant + publisher IT | Within 2 weeks of project kick-off |
| G2 | Audit log store does not exist (D6) — write destination for A9 undefined | File 04 §3 A9; File 04 KPI K6; File 04 Failure mode F6 | Discovery Q8: confirm minimum audit-record standard with Eleanor; evaluate ScholarOne workflow notes API as audit store; if insufficient, design lightweight external audit service | Publisher IT + EiC | Within 4 weeks of project kick-off |
| G3 | AE Tracker governance unconfirmed (U-04, D4) — C-10 feature blocked | File 02 C-10 (HUMAN_LED_WITH_AGENT_SUPPORT, blocked); File 04 Failure mode F7 | Discovery Q7: ask Eleanor directly whether AE Tracker data can be agent-read; if yes, confirm governance framework and move D4 to "available pending integration" | Prof. Eleanor Whittaker (EiC) | Discovery session (immediate) |
| G4 | Billing system / ScholarOne gating relationship unconfirmed | File 05 §3 (billing analysis) | Ask publisher IT: does the ScholarOne full-text API endpoint gate on APC payment status or any billing state? If no, close gap permanently. If yes, design ScholarOne config fix. | Publisher IT | Within 2 weeks of project kick-off |
| G5 | iThenticate structured export format unconfirmed (D3) | File 02 C-08 (data readiness score 4 — may need to drop to 2 if PDF-only) | Request iThenticate API/export documentation from publisher IT; test structured export availability | Publisher IT | Within 2 weeks of project kick-off |
| G6 | Novelty threshold language not confirmed (U-02, D5) — A8 rationale template language stubs blocked | File 04 §8 A8 buildability; File 04 Failure mode F4 | Discovery Q3: ask Eleanor for any existing approved novelty language; if none, flag as editorial board agenda item required before A8 language stubs can be deployed | Prof. Eleanor Whittaker (EiC) + editorial board | Discovery session then editorial board meeting |
| G7 | AI governance policy status unknown (U-03) | File 04 entire scope — could restrict agent to non-drafting activities only | Discovery Q5: ask Eleanor/publisher whether any AI governance policy has been adopted, is in progress, or has not been considered | Prof. Eleanor Whittaker (EiC) + publisher board | Discovery session (immediate) — high blocking if policy is restrictive |
| G8 | False-accept / false-reject risk tolerance not stated (U-05) | File 04 KPI K3 (target provisional); File 04 Escalation triggers E3, E4 thresholds | Discovery Q6: ask Eleanor explicitly for her priority — is a false-accept (poor paper enters peer review) worse or better than a false-reject (good paper desk-rejected)? | Prof. Eleanor Whittaker (EiC) | Discovery session (immediate) — needed for K3 target and flag thresholds |

---

## 5. Assumptions and Confidence Notes

| Assumption | Tag | Confidence | Validation action |
|------------|-----|-----------|-------------------|
| ScholarOne REST APIs are available (stated in scenario); schema/field dictionary is not confirmed | [SCENARIO] (availability); [ASSUMED] (schema) | High (available); Low (schema details) | Action pack A — publisher IT engagement |
| iThenticate is integrated with ScholarOne and produces per-submission reports automatically | [SCENARIO] | High | Confirm report format (structured vs. PDF-only) in action pack A |
| Crossref public API is available without authentication; polite API is sufficient for JASI submission volumes (~1,400/yr = ~4/day average) | [INFERRED] | High | Confirm JASI Crossref member status to access enhanced API if needed |
| AE Tracker is Eleanor's personal spreadsheet with no API and no publisher governance | [SCENARIO] — confirmed by artefact 6.2 | High | Governance authorization question for Eleanor (discovery Q7) |
| Society publisher billing system operates on batch exports (not real-time API) and is likely NOT integrated with ScholarOne full-text gating | [INFERRED from typical society publisher infrastructure] | Medium | Confirm with publisher IT (G4) |
| No structured audit log store currently exists for editorial decisions | [ASSUMED — no mention of one in scenario or discovery] | Low-Medium | Confirm in discovery Q8 |
| Approved novelty threshold language does not exist as a written document | [ASSUMED — not mentioned in scenario or discovery] | Low-Medium | Discovery Q3 |
| Publisher AI governance policy has not been formally adopted (neither confirmed nor rejected) | [ASSUMED] | Low | Discovery Q5 — high blocking if wrong in either direction |
| All four S3 stream activities run on full 1,400-submission funnel (not just the 630 that proceed to peer review) | [INFERRED — desk-review decisions require novelty check even for eventual desk-rejects] | Medium | Confirm with Eleanor whether S3 runs on all submissions or only those that pass S1+S2 |
