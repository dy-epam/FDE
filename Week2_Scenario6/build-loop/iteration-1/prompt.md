# Iteration 1 — JASI Novelty Evidence Agent (Agent Purpose Document build)

> **Context for Claude Code.** This is a **self-contained** Agent Purpose Document for the JASI Novelty Evidence Agent. Do NOT ask to load other files; if this document is insufficient to build a part, surface the gap as a question — that is the point of this exercise.
>
> **Instructions:**
> 1. Tell me what you can build confidently from this document alone, without asking any questions.
> 2. Tell me what questions you need answered before building the rest — each question is a gap in this document.
> 3. Build the parts you are confident about. Write code to `Week2_Scenario6/src/`.
> 4. At the end of your output, list every place the document was ambiguous and you had to make a call.

---

# Agent Purpose Document
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Target stream: S3 — Novelty Assessment
> Agent name: JASI Novelty Evidence Agent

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

### Out of scope

- Issuing any novelty verdict, score, or recommendation — permanently out of scope
- Authoring or sending any author-facing communication
- Interpreting the adequacy of cited methodology (S2 scope)
- Performing iThenticate similarity analysis (S4 scope)
- Making AE assignment decisions or routing recommendations
- Accessing the AE Tracker (Excel)

---

## 3. Activity Catalog

| Activity ID | Activity | Trigger | Inputs | Output | Human touchpoint |
|-------------|----------|---------|--------|--------|------------------|
| A1 | Ingest manuscript and extract structured contribution claims | Submission enters S3 queue in ScholarOne (workflow state change event) | ScholarOne manuscript record (PDF/XML full text via API) | Structured claim list: {claim_id, claim_text, claim_section, confidence_of_extraction} | AE reviews extracted claims at pack-open; flags miscategorized claims |
| A2 | Execute Crossref reference verification for all cited prior works | A1 completes successfully | Reference list from A1 extraction; Crossref API | Enriched reference list: {ref_id, crossref_doi, title, journal, year, authors, citation_count, match_confidence} | AE notified if >20% of references fail Crossref match (low-coverage signal) |
| A3 | Build prior-work proximity map (claim-to-reference linkage) | A2 completes successfully | Claim list (A1); enriched reference list (A2) | Proximity map: {claim_id, linked_ref_ids, overlap_type, overlap_description, proximity_score_raw} | AE reviews proximity map as part of evidence pack; can annotate disagreements |
| A4 | Generate novelty signal summary — deterministic pattern flags only | A3 completes | Proximity map (A3); venue metadata from A2 | Signal summary: list of flags from controlled vocabulary — "SMALL_DELTA_RISK", "RESTATEMENT_RISK", "SELF_CITATION_OVERLAP", "OPTICS_RISK_VENUE", "INSUFFICIENT_CROSSREF_COVERAGE". No verdict, no score. | AE reviews flags; each flag includes the specific evidence that triggered it |
| A5 | Flag "small delta" patterns with citation evidence | Triggered within A4 when proximity_score_raw exceeds a deterministic threshold for any claim-reference pair | Proximity map (A3); claim confidence scores (A1) | Small-delta flag records: {claim_id, ref_id, overlap_summary, triggering_evidence_text, flag_type: "SMALL_DELTA_RISK"} | AE must explicitly confirm or dismiss each small-delta flag before finalizing decision |
| A6 | Flag competitor-publication optics risk with venue metadata | Triggered within A4 when cited work is from same venue/year and claim overlap is high | Proximity map (A3); venue metadata (A2) | Optics-risk flag records: {claim_id, ref_id, venue, year, flag_type: "OPTICS_RISK_VENUE", rationale} | EiC is copied on evidence pack when OPTICS_RISK_VENUE flag is present |
| A7 | Assemble evidence pack for AE/EiC review | A4 (and optionally A5, A6) complete | All outputs from A1–A6; submission metadata from ScholarOne | Structured evidence pack: {submission_id, extracted_claims, reference_map, proximity_map, signal_flags, crossref_coverage_note, pack_generation_timestamp, BLANK: "AE verdict:", BLANK: "Reasoning:"} | AE opens pack as first step of novelty review; pack is the primary review document |
| A8 | Generate draft rationale template for AE/EiC completion | A7 complete | Evidence pack (A7); submission metadata | Draft rationale template with: approved language stubs for common patterns (small-delta, restatement, genuine contribution), signal flag references pre-populated as evidence placeholders, BLANK sections: "AE final assessment:", "EiC endorsement:", "Override reason (if applicable):" | AE must fill all blank sections; EiC must endorse any borderline-reject rationale |
| A9 | Log outcome to audit trail after human decision is recorded | AE or EiC records decision in ScholarOne (decision state change event) | Decision outcome from ScholarOne; completed rationale from A8; agent pack from A7 | Immutable audit record: {submission_id, agent_pack_id, decision_outcome, rationale_text, human_decision_owner, decision_timestamp, flags_at_decision_time, override_notes_if_any} | EiC reviews audit logs quarterly; audit records must not be modified post-write |

---

## 4. KPI Framework

| KPI | Definition | Target |
|-----|-----------|--------|
| K1 | Evidence pack generation rate — % of S3 cases with complete pack before AE first-open | ≥90% |
| K2 | AE review time per case (with agent) | ≤14 min/case (30% reduction from ~20 min baseline) |
| K3 | False-accept rate at desk (novelty) | <5% reviewer novelty-flag rate |
| K4 | Small-delta flag precision — % of SMALL_DELTA_RISK flags AE confirms as correct | ≥70% AE confirmation rate |
| K5 | Evidence pack completeness — % of packs with Crossref match rate ≥80% | ≥80% of packs |
| K6 | Audit trail completeness — % of S3 decisions with complete A9 record | 100% |
| K7 | Escalation-to-EiC rate | Establish baseline in first 6 months |

---

## 5. Autonomy Matrix

| Activity ID | Autonomy level | Why | Oversight rule |
|-------------|---------------|-----|----------------|
| A1 — Ingest + extract contribution claims | Acts + Human Notified | Extraction is structured NLP from defined manuscript sections; errors are non-consequential — AE reviews claims before any decision. | AE reviews extracted claims at pack-open. Claims below 0.6 confidence flagged for AE manual review. |
| A2 — Crossref reference verification | Acts + Human Notified | Deterministic API lookup; no editorial judgment. Errors surfaced in coverage note. | AE notified if >20% of references fail Crossref match. |
| A3 — Build prior-work proximity map | Acts + Human Notified | Algorithmic linkage; proximity scoring is deterministic. Map is input to human review, not a verdict. | AE reviews full proximity map in evidence pack. |
| A4 — Generate novelty signal summary + flags | Proposes + Human Approves | Flags influence human judgment, so human must explicitly confirm/dismiss before decision is logged. | AE must interact with flags (confirm or dismiss each) before novelty recommendation is logged. Unchecked flags block decision logging. |
| A5 — Flag small-delta patterns | Proposes + Human Approves | Deterministic trigger but consequential influence on AE's desk-reject decision. Explicit AE confirmation required per flag. | Each SMALL_DELTA_RISK flag requires explicit AE confirm/dismiss action. If AE dismisses, dismissal reason must be logged (A9). |
| A6 — Flag optics risk with venue metadata | Proposes + Human Approves | Optics risk flags may trigger EiC involvement. Flag is evidence, not verdict. | EiC automatically copied on evidence pack whenever OPTICS_RISK_VENUE flag is present. |
| A7 — Assemble evidence pack | Acts + Human Notified | Assembly is mechanical aggregation of A1–A6 outputs. Human reviews before any decision. | AE receives pack delivery notification. AE cannot log S3 decision without opening pack. |
| A8 — Generate draft rationale template | Proposes + Human Approves | All verdict and reasoning fields are blank and must be human-filled. No draft text may reach any author. | AE fills all blank fields. EiC must endorse any borderline-reject rationale. Named human approval mandatory before any author-facing letter is drafted. |
| A9 — Log outcome to audit trail | Acts + Human Notified | Deterministic write triggered by confirmed human decision. No editorial judgment involved. | Audit records are immutable post-write. Any correction requires EiC authorization and creates a correction record, not an overwrite. |

---

## 6. Escalation Triggers

| Trigger ID | Trigger | Escalate to | Response SLA |
|------------|---------|-------------|-------------|
| E1 | >20% of references fail Crossref match | AE (assigned) | At pack delivery |
| E2 | A1 extraction confidence <0.6 for >30% of claims | AE (assigned) | Before AE reviews proximity map |
| E3 | OPTICS_RISK_VENUE flag triggered | Prof. Eleanor Whittaker (EiC) | EiC reviews within 3 business days |
| E4 | AE marks case as BP-5 (borderline novelty — substance/optics conflict) | EiC + AE joint review | EiC and AE consult within 5 business days |
| E5 | Rationale template requires borderline-reject language — EiC rewrite trigger | Prof. Eleanor Whittaker (EiC) | EiC reviews and edits draft within 3 business days |
| E6 | ScholarOne API failure — any agent workflow step cannot complete | Editorial Assistant + publisher IT | 4-hour IT response SLA |
| E7 | Audit trail write (A9) fails after human decision recorded | Editorial Assistant | EA manually completes within 1 business day |

---

## 7. Failure Modes

| Failure mode | Consequence | Detection | Mitigation |
|--------------|-------------|-----------|-----------|
| F1: Claim extraction misses primary contribution | Incomplete evidence pack; proximity map built on wrong claims | Low extraction confidence (<0.6) for primary claim section | Tag all claims with confidence score; require AE to confirm claim list |
| F2: Crossref coverage gaps for emerging-field papers | Proximity map lacks key prior works; false-accept risk | Pack header shows match rate <80% | Flag low-coverage explicitly in pack header; AE must acknowledge |
| F3: Flag vocabulary drift — SMALL_DELTA_RISK applied to genuinely novel papers | Erodes trust in agent; AEs ignore flags | AE dismissal rate on SMALL_DELTA_RISK exceeds 50% over any 30-day period | Monitor K4 monthly; if <50%, pause flag generation and trigger review |
| F4: A8 draft rationale used as-is without human fill | Author receives agent-generated text as if human-authored | Pre-send checklist requires all blank fields confirmed filled | Block any send action if A8 blank fields are empty. No override permitted. |
| F5: ScholarOne schema changes break A1 ingestion | Evidence packs not generated; S3 queue backed up | A1 failure event; zero pack generation rate within 24 hours | Daily health check; manual fallback SLA 4 hours |
| F6: Audit trail write failure creates undocumented decision | Governance gap; cannot reconstruct decision rationale | A9 write error; mismatch between ScholarOne decisions and audit records | Daily reconciliation job; alert EA on any mismatch |
| F7: AE Tracker data read without governance confirmation | Privacy/governance violation | Discovery Q7 unanswered; C-10 released before authorization | Gate C-10 on explicit confirmation from Eleanor |

---

## 8. Buildability Split

### Can be built now

- **A2 (Crossref reference verification):** Crossref public API available, no auth required, rate limits known. Buildable as standalone service.
- **A9 (Audit trail logging):** Write schema can be defined now. Schema definition is not blocked.
- **Evidence pack format definition (A7 structure):** Pack structure (claim list, reference map, proximity map, flag list, blank verdict fields) can be fully specified and templated now.

### Blocked pending clarification

| Activity | Blocker |
|----------|---------|
| A1 — Claim extraction | ScholarOne full-text access and API field schema unconfirmed |
| A4 — Novelty signal flag vocabulary | Approved novelty threshold language not confirmed |
| A8 — Draft rationale template language stubs | Approved language stubs require confirmed policy; AI governance policy unknown |
| A9 — Audit trail write destination | Audit log store undefined |

### Blocked pending integration

| Activity | Blocker |
|----------|---------|
| A1 — Full-text ingestion | ScholarOne REST API schema not confirmed |
| A3 — Proximity map | Depends on A1 completing |
| A5, A6 — Flag generation | Depends on A3 + confirmed flag vocabulary |
