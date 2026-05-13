# 04 — Agent Purpose Document
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Target stream: S3 — Novelty Assessment
> Agent name: JASI Novelty Evidence Agent
> Source material: enriched_scenarios.md (Scenario 6), discovery-session-result.md, files 01–03
> Author: ATX Stage 4 synthesis

---

## 1. Agent Purpose

### Purpose statement

The JASI Novelty Evidence Agent assembles structured, evidence-based packages that support AE and EiC desk-review judgment for submitted manuscripts in the Novelty Assessment stream (S3). The agent extracts contribution claims, maps them to prior literature via Crossref and reference analysis, identifies proximity signals and "small delta" patterns, and delivers a complete evidence pack to the assigned AE. The agent does not produce a novelty verdict. All editorial decisions remain with named human reviewers.

### Target work stream

S3 — Novelty Assessment (~1,400 cases/year; ~20 min/case current-state; target: reduce AE active-reading time per case through pre-structured evidence, not eliminate human judgment).

### In-scope outcomes

1. AE receives a structured evidence pack before opening the manuscript, containing extracted contribution claims, matched prior works, proximity signals, and pattern flags.
2. Borderline "small delta" cases are proactively surfaced with citation evidence before AE reads, reducing the chance that a low-novelty paper consumes full AE review time before the issue is identified.
3. EiC receives pre-structured rationale templates for borderline rejection cases, reducing the time spent drafting from scratch.
4. Every agent action and human decision is logged to a structured audit trail, preserving the override evidence required by editorial governance.
5. Evidence packs always end with blank human-fill fields ("AE verdict:" and "Reasoning:") that must be completed before any downstream action.

---

## 2. Scope Boundaries

### In scope

- Structured extraction of explicit contribution claims from manuscript abstract and introduction sections
- Crossref reference verification and metadata enrichment for cited prior works
- Building a claim-to-reference proximity map: which cited works overlap with claimed contributions
- Generating deterministic pattern flags: "small delta from cited work," "restatement risk," "venue/timing optics risk"
- Assembling a structured evidence pack per manuscript in a standard format
- Generating a draft rationale template (human-fill verdict and reasoning fields)
- Logging all agent actions and human-recorded decisions to the audit trail
- Surfacing queue prioritization suggestions based on completeness of extraction (not novelty judgment)

### Out of scope

- Issuing any novelty verdict, score, or recommendation — this is permanently out of scope
- Authoring or sending any author-facing communication — no agent-originated text reaches an author without named human approval
- Interpreting the adequacy of cited methodology (that is S2 scope)
- Performing iThenticate similarity analysis (that is S4 scope)
- Making AE assignment decisions or routing recommendations (that is C-10 scope, currently blocked on governance)
- Accessing or reading the AE Tracker (Excel) without explicit governance confirmation (U-04 and discovery Q7 required first)
- Performing any post-desk-review workflow steps (production, peer-review coordination, publication)

### Non-goals

- Replacing AE expertise: the agent is a research assistant, not a reviewer substitute
- Providing a complete literature review: the agent flags proximity signals from cited references only; it does not perform independent literature search beyond Crossref lookups of cited works
- Automating the editorial rejection decision: the agent's evidence pack informs but does not substitute for human deliberation
- Guaranteeing Crossref coverage completeness: Crossref is used as a primary signal; gaps in Crossref coverage are flagged, not silently assumed complete

---

## 3. Activity Catalog

| Activity ID | Activity | Trigger | Inputs | Output | Human touchpoint |
|-------------|----------|---------|--------|--------|------------------|
| A1 | Ingest manuscript and extract structured contribution claims | Submission enters S3 queue in ScholarOne (workflow state change event) | ScholarOne manuscript record (PDF/XML full text via API) | Structured claim list: {claim_id, claim_text, claim_section, confidence_of_extraction} | AE reviews extracted claims at pack-open; flags miscategorized claims |
| A2 | Execute Crossref reference verification for all cited prior works | A1 completes successfully | Reference list from A1 extraction; Crossref API | Enriched reference list: {ref_id, crossref_doi, title, journal, year, authors, citation_count, match_confidence: float 0.0–1.0 — DOI exact match → 1.0; title fuzzy match via Crossref score → normalised to 0.0–1.0 using CROSSREF_SCORE_THRESHOLD = 0.35 (provisional — requires calibration against real JASI reference lists); reference is "unmatched" if match_confidence < 0.35; E1 escalation fires when unmatched_count / total_refs > 0.20} | AE notified if >20% of references fail Crossref match (low-coverage signal) |
| A3 | Build prior-work proximity map (claim-to-reference linkage) | A2 completes successfully | Claim list (A1); enriched reference list (A2) | Proximity map: {claim_id, linked_ref_ids, overlap_type, overlap_description, proximity_score_raw: float 0.0–1.0 — iteration-1 algorithm: Jaccard keyword overlap between claim_text tokens and reference title+abstract tokens (lowercase, stop-words removed, 3+ char tokens); overlap_type classification: ≥0.65 → SAME_METHOD, ≥0.40 → EXTENDS_PRIOR, ≥0.20 → INCREMENTAL_DELTA, else UNRELATED} | AE reviews proximity map as part of evidence pack; can annotate disagreements |
| A4 | Generate novelty signal summary — deterministic pattern flags only | A3 completes | Proximity map (A3); venue metadata from A2 | Signal summary: list of flags from controlled vocabulary — "SMALL_DELTA_RISK", "RESTATEMENT_RISK", "SELF_CITATION_OVERLAP", "OPTICS_RISK_VENUE", "INSUFFICIENT_CROSSREF_COVERAGE". No verdict, no score. | AE reviews flags; each flag includes the specific evidence that triggered it |
| A5 | Flag "small delta" patterns with citation evidence | Triggered within A4 when proximity_score_raw ≥ 0.65 for any claim-reference pair (provisional threshold — requires calibration against K4 AE dismissal rate over first 30 days; severity: HIGH if ≥ 0.80, MEDIUM if 0.65–0.80; threshold changes require EiC sign-off and are breaking changes to flag logic) | Proximity map (A3); claim confidence scores (A1) | Small-delta flag records: {claim_id, ref_id, overlap_summary, triggering_evidence_text, flag_type: "SMALL_DELTA_RISK", severity: "HIGH"\|"MEDIUM"} | AE must explicitly confirm or dismiss each small-delta flag before finalizing decision |
| A6 | Flag competitor-publication optics risk with venue metadata | Triggered within A4 when all three hold: (1) proximity_score_raw ≥ 0.50, (2) reference.journal matches submission target journal (case-insensitive ISSN or short-name match; ISSN preferred), (3) \|reference.year − submission_year\| ≤ 1 | Proximity map (A3); venue metadata (A2) | Optics-risk flag records: {claim_id, ref_id, venue, year, flag_type: "OPTICS_RISK_VENUE", rationale} | EiC is copied on evidence pack when OPTICS_RISK_VENUE flag is present (because EiC manages field-relationship risk per artefact 6.3) |
| A7 | Assemble evidence pack for AE/EiC review | A4 (and optionally A5, A6) complete | All outputs from A1–A6; submission metadata from ScholarOne | Structured evidence pack: {submission_id, extracted_claims, reference_map, proximity_map, signal_flags, crossref_coverage_note, pack_generation_timestamp, BLANK: "AE verdict:", BLANK: "Reasoning:"} | AE opens pack as first step of novelty review; pack is the primary review document |
| A8 | Generate draft rationale template for AE/EiC completion | A7 complete | Evidence pack (A7); submission metadata | Draft rationale template with: approved language stubs for common patterns (small-delta, restatement, genuine contribution), signal flag references pre-populated as evidence placeholders, BLANK sections: "AE final assessment:", "EiC endorsement:", "Override reason (if applicable):" | AE must fill all blank sections; EiC must endorse any borderline-reject rationale before letter is drafted (BP-7 constraint) |
| A9 | Log outcome to audit trail after human decision is recorded | AE or EiC records decision in ScholarOne (decision state change event) | Decision outcome from ScholarOne; completed rationale from A8; agent pack from A7 | Immutable audit record: {submission_id, agent_pack_id, decision_outcome, rationale_text, human_decision_owner, decision_timestamp, flags_at_decision_time, override_notes_if_any} | EiC reviews audit logs quarterly; audit records are governance-grade and must not be modified post-write |

---

## 4. KPI Framework

| KPI | Definition | Baseline | Target | Measurement method | Reporting cadence |
|-----|-----------|---------|--------|-------------------|-------------------|
| K1: Evidence pack generation rate | % of S3 cases where agent delivers a complete evidence pack before AE first-open | 0% (no agent; AE reads cold) | ≥90% of S3 cases receive complete pack before AE opens manuscript | ScholarOne event log: compare pack_delivered_timestamp vs. AE_first_open_timestamp | Monthly |
| K2: AE review time per case (with agent) | Average active-reading time AE spends per S3 case after evidence pack is available | ~20 min/case (current-state estimate [INFERRED]) | ≤14 min/case (30% reduction target) | ScholarOne time-in-state logging from AE assignment to recommendation submitted | Monthly; reviewed at 90-day milestone |
| K3: False-accept rate at desk (novelty) | % of papers passed to peer review that reviewers subsequently flag as "insufficient novelty — should have been desk-rejected" | Unknown — no current tracking [ASSUMED] | Establish baseline in first 6 months; target <5% reviewer novelty-flag rate [PROVISIONAL — pending U-05] | Peer reviewer feedback forms (requires ScholarOne field addition); manual tracking initially | Quarterly |
| K4: Small-delta flag precision | % of SMALL_DELTA_RISK flags that AEs confirm as correct (vs. dismiss as false positive) | 0% (no flag system exists) | ≥70% AE confirmation rate on SMALL_DELTA_RISK flags within 6 months of deployment | AE confirmation/dismissal rate on flags logged in audit trail (A9) | Monthly |
| K5: Evidence pack completeness | % of packs where Crossref reference match rate ≥80% (sufficient coverage signal) | Unknown — Crossref coverage rate for JASI submissions unconfirmed [ASSUMED] | ≥80% of packs achieve ≥80% Crossref match rate | Agent log: reference_count vs. crossref_match_count per pack | Monthly |
| K6: Audit trail completeness | % of S3 desk decisions (accept-to-review + desk-reject) with a complete, human-filled audit record (A9) | 0% (no structured audit trail currently) | 100% of desk decisions have complete audit record within 5 business days of decision | Audit log completeness check: decision records with all required fields filled | Weekly |
| K7: Escalation-to-EiC rate | % of S3 cases that trigger EiC escalation (BP-5, ET-5) | Unknown — currently via informal Slack [SCENARIO] | Establish baseline in first 6 months; no reduction target until baseline known | Escalation event log (A9 audit trail, escalation field) | Quarterly |

---

## 5. Autonomy Matrix

| Activity ID | Autonomy level | Why | Oversight rule |
|-------------|---------------|-----|----------------|
| A1 — Ingest + extract contribution claims | Acts + Human Notified | Extraction is structured NLP from defined manuscript sections; low judgment required. Errors are non-consequential — AE reviews claims before any decision. | AE reviews extracted claims at pack-open. Agent logs extraction confidence scores; claims below 0.6 confidence are flagged for AE manual review. |
| A2 — Crossref reference verification | Acts + Human Notified | Deterministic API lookup with no editorial judgment. Errors (missing matches) are surfaced in coverage note, not silently passed through. | AE notified if >20% of references fail Crossref match. Agent does not proceed to A3 without logging coverage gap. |
| A3 — Build prior-work proximity map | Acts + Human Notified | Algorithmic claim-to-reference linkage; proximity scoring is deterministic. Map is input to human review, not a verdict. | AE reviews full proximity map in evidence pack. Agent logs proximity_score_raw; AE can annotate disagreements. |
| A4 — Generate novelty signal summary + flags | Proposes + Human Approves | Flags are generated from controlled vocabulary with deterministic trigger conditions. However, flags in the evidence pack influence human judgment, so human must explicitly review and confirm/dismiss before decision. | AE must open evidence pack and interact with flags (confirm or dismiss each) before novelty recommendation is logged. Unchecked flags block decision logging. |
| A5 — Flag small-delta patterns | Proposes + Human Approves | Same as A4 — deterministic trigger but consequential influence on AE's desk-reject decision. Explicit AE confirmation required per flag. | Each SMALL_DELTA_RISK flag requires explicit AE confirm/dismiss action. If AE dismisses flag, dismissal reason must be logged (A9). |
| A6 — Flag optics risk with venue metadata | Proposes + Human Approves | Optics risk flags may trigger EiC involvement (artefact 6.3). EiC copy on evidence pack when triggered. Flag is evidence, not verdict. | EiC is automatically copied on evidence pack whenever OPTICS_RISK_VENUE flag is present. EiC may intervene before AE finalizes. |
| A7 — Assemble evidence pack | Acts + Human Notified | Assembly is mechanical aggregation of A1–A6 outputs. Pack is not sent to author; it is an internal AE document. Human reviews pack before making any decision. | AE receives pack delivery notification. Pack is the required first document for any S3 review. AE cannot log S3 decision without opening pack (enforced via ScholarOne workflow state). |
| A8 — Generate draft rationale template | Proposes + Human Approves | Draft template includes pre-populated evidence placeholders and structural scaffolding only. All verdict and reasoning fields are blank and must be human-filled. No draft text may be sent to any author. | Permitted agent output: section headers, blank fields, pre-populated flag IDs as evidence references, structural guidance labels. NOT permitted (until U-03 AI governance policy confirmed): any natural-language prose authored by the agent, any language interpretable as a novelty judgment. AE fills all substantive fields. EiC must endorse any borderline-reject rationale. Named human approval mandatory before any author-facing letter is drafted from the template. |
| A9 — Log outcome to audit trail | Acts + Human Notified | Audit logging is a deterministic write operation triggered by confirmed human decision. No editorial judgment is involved. | EiC reviews audit logs quarterly. Audit records are immutable post-write; any correction requires EiC authorization and creates a correction record, not an overwrite. |

---

## 6. Escalation Triggers

| Trigger ID | Trigger | Detection signal | Escalate to | Response SLA | Temporary fallback |
|------------|---------|-----------------|-------------|-------------|-------------------|
| E1 | >20% of references in A2 fail Crossref match | Agent log: crossref_match_rate < 0.80 after A2 completes | AE (assigned) | AE notified at pack delivery; AE decides whether to proceed with partial evidence or request manual literature check | AE proceeds with reduced-evidence pack; coverage gap prominently displayed in pack header |
| E2 | A1 extraction confidence <0.6 for >30% of extracted claims | Agent log: low_confidence_claim_rate > 0.30 | AE (assigned) | AE reviews flagged claims manually before reviewing proximity map | AE manually re-extracts claims from source; agent logs manual override |
| E3 | OPTICS_RISK_VENUE flag triggered (A6) | Agent detects venue metadata match with high proximity score | Prof. Eleanor Whittaker (EiC) — copy on pack | EiC reviews within 3 business days; may intervene before AE finalizes | AE holds final recommendation until EiC acknowledges receipt of escalation |
| E4 | AE marks case as BP-5 (borderline novelty — substance/optics conflict) | AE flags case manually after reviewing evidence pack | Prof. Eleanor Whittaker (EiC) + AE joint review | EiC and AE consult within 5 business days (ET-5 from file 02) | AE logs "pending EiC consultation" in ScholarOne; case does not proceed until joint decision recorded |
| E5 | Rationale template A8 requires borderline-reject language — EiC rewrite trigger | AE marks rationale as "borderline novelty rejection" when completing A8 blank fields | Prof. Eleanor Whittaker (EiC) | EiC reviews and edits draft rationale within 3 business days (BP-7, BP-3) | EiC holds letter send until personal review complete; no author communication permitted in interim |
| E6 | ScholarOne API failure — any agent workflow step cannot complete | API error response or timeout on any A1/A2/A7/A9 call | Editorial Assistant + publisher IT | 4-hour IT response SLA; manual fallback activated within 4 hours (ET-8 from file 02) | AE performs manual desk-review without agent evidence pack; decision logged manually by EA; incident recorded |
| E7 | Audit trail write (A9) fails after human decision recorded | A9 write returns error or confirmation of incomplete record | Editorial Assistant | EA manually completes audit record within 1 business day; flags to EiC | EA maintains paper-based log for decisions until A9 write confirmed; retrospective digital entry after recovery |

---

## 7. Failure Modes

| Failure mode | Consequence | Detection | Mitigation |
|--------------|-------------|-----------|-----------|
| F1: Claim extraction misses primary contribution | AE receives incomplete evidence pack; proximity map built on wrong claims; small-delta risk missed | Low extraction confidence score (<0.6) for primary claim section; AE flags disagreement at pack-open | Tag all claims with confidence score; require AE to confirm claim list before proceeding; escalate E2 if confidence rate low |
| F2: Crossref coverage gaps for emerging-field papers | Proximity map lacks key prior works; novelty appears stronger than it is; false-accept risk for reviewer pool | Pack header coverage note shows match rate <80%; AE can request manual search | Flag low-coverage explicitly in pack header; AE must acknowledge gap before proceeding; do not suppress gap to make pack appear complete |
| F3: Flag vocabulary drift — "SMALL_DELTA_RISK" applied to genuinely novel papers | AE receives false-positive flag; erodes trust in agent; AEs begin ignoring flags | AE dismissal rate on SMALL_DELTA_RISK exceeds 50% over any 30-day period (K4 falling below 50% threshold) | Monitor K4 flag precision monthly; if precision falls below 50%, pause flag generation and trigger flag logic review with editorial team |
| F4: A8 draft rationale template used as-is without human fill | Author receives agent-generated text as if human-authored; language stubs not tailored; reputational risk | Pre-send checklist requires all blank fields confirmed filled; named human sign-off captured in audit trail | Enforce blank-field completion check at A8 before any downstream workflow step. Block any send action if A8 blank fields are empty. No override permitted. |
| F5: ScholarOne schema changes break A1 ingestion | Agent cannot extract claims; evidence packs not generated; S3 queue backed up manually | A1 failure event; zero pack generation rate detected within 24 hours of schema change | Subscribe to ScholarOne schema change notifications (publisher IT); maintain integration test on A1 with daily health check; manual fallback SLA 4 hours |
| F6: Audit trail write failure creates undocumented decision | Governance gap; cannot reconstruct decision rationale if plagiarism/novelty dispute arises post-publication | A9 write error logged; mismatch between decision count in ScholarOne and audit record count | Daily reconciliation job: compare ScholarOne desk decisions vs. audit records; alert EA on any mismatch; manual completion required before end of business day |
| F7: AE Tracker data read without governance confirmation | Privacy/governance violation; breaches Eleanor's private coordination; trust damage | Discovery Q7 unanswered; C-10 feature released before governance confirmed | Gate C-10 feature on explicit confirmation from Eleanor; do not deploy AE Tracker read capability until Q7 is answered affirmatively |

---

## 8. Buildability Split

### Can be built now (Wave 1 / pre-discovery-resolution)

The following activities have sufficient design clarity to begin technical specification and prototype development, subject to ScholarOne schema confirmation being the primary prerequisite:

- **A2 (Crossref reference verification):** Crossref public API is available with no auth required; rate limits are known; reference parsing can begin from standard bibliographic formats. Buildable as standalone service.
- **A9 (Audit trail logging):** Write schema for audit records can be defined now; trigger mechanism can be designed pending ScholarOne write-API confirmation. Schema definition is not blocked.
- **Evidence pack format definition (A7 structure):** The pack structure (claim list, reference map, proximity map, flag list, blank verdict fields) can be fully specified and templated now. Content generation (A1–A6) is partially blocked; format design is not.

### Blocked pending clarification (discovery-dependent)

| Activity | Blocker | Required discovery answer |
|----------|---------|--------------------------|
| A1 — Claim extraction ingestion | ScholarOne full-text access and API field schema unconfirmed (U-01) | Q1: What ScholarOne API events/fields are available? |
| A4 — Novelty signal flag vocabulary | Approved novelty threshold language not confirmed (U-02, U-05) | Q3: What written novelty threshold language has editorial board approved? Q6: Eleanor's explicit risk tolerance? |
| A8 — Draft rationale template language stubs | Approved language stubs require confirmed policy (U-02); AI governance policy could restrict agent-generated content in editorial records (U-03) | Q3, Q4, Q5 |
| A9 — Audit trail write destination | Audit log store undefined; may need to be built (D6). **Interim implementation (do not wait):** append-only JSONL file at `AUDIT_LOG_PATH` env var (default `./audit/evidence-audit.jsonl`). Immutability enforced at application level (append mode only; no delete/update). Daily reconciliation job alerts EA on record count mismatch. Production write target (relational DB / SIEM / WORM) confirmed in discovery Q8 before Wave 2. | Q8: Minimum decision-note standard for borderline desk rejects? |

### Blocked pending integration (systems-dependent)

| Activity | Blocker | Required integration action |
|----------|---------|----------------------------|
| A1 — Full-text ingestion | ScholarOne REST API schema not confirmed; full-text access mode unconfirmed | Complete action pack A (ScholarOne API audit); confirm full-text read endpoint |
| A3 — Proximity map | A1 must complete first; depends on ScholarOne full-text | Same as A1 |
| A5, A6 — Flag generation | Depends on A3 completion and confirmed flag vocabulary | A1 + policy confirmation |

---

## 9. Integration Interface (iteration 1)

| Activity | Iteration-1 invocation | Target invocation (Wave 2) |
|---|---|---|
| A1 trigger | CLI call: `jasi-novelty-agent run --submission-id <id> --claims-source fixture` — human operator initiates per-submission run using fixture data | ScholarOne webhook: POST event `submission_state_changed` where `new_state = S3_QUEUE_ENTERED` |
| A9 trigger | CLI call: `jasi-novelty-agent log-decision --submission-id <id> --outcome <outcome> --decision-owner <name>` — human operator records decision after AE/EiC action | ScholarOne webhook: POST event `decision_recorded` with decision payload |

Until Wave 2 webhook integration is confirmed and tested, all runs are manually invoked. This is intentional: manual invocation makes the human decision point explicit at every step and prevents the agent from running autonomously before escalation triggers are tested against real submissions.

---

### Required discovery follow-ups (before Wave 2 S3 build commitment)

1. **Action A (U-01):** ScholarOne API schema audit — obtain full field dictionary and confirm full-text read + write-back capability
2. **Action B (U-02):** Obtain or draft audit-grade decision taxonomy with Eleanor's sign-off
3. **Action C (U-03):** Confirm publisher AI governance policy status; if policy in progress, get provisional scope constraints
4. **Action D (U-05):** Obtain Eleanor and board statement on false-accept vs. false-reject risk tolerance — needed to set K3 KPI targets and flag trigger thresholds
5. **Action E (discovery Q3):** Obtain copy of any existing approved novelty threshold language; if none, flag as policy gap requiring editorial board resolution before A8 rationale templates can use novelty-specific language
