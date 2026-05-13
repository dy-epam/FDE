# 02 — Delegation Suitability Matrix
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Source material: enriched_scenarios.md (Scenario 6), discovery-session-result.md, 01-cognitive-load-map.md
> Author: ATX Stage 2 synthesis

---

## 1. Method and Scoring Scale

### Scoring dimensions (1–5 scale)

| Dimension | 1 (worst for automation) | 5 (best for automation) |
|-----------|--------------------------|------------------------|
| **Rule clarity** | Highly contextual; no codifiable rules | Fully rule-governed; deterministic logic |
| **Exception volatility** | Exceptions are frequent, unpredictable, high-stakes | Exceptions are rare, predictable, low-stakes |
| **Risk/compliance sensitivity** | High: errors cause reputational, legal, or governance harm | Low: errors are easily corrected with no external consequence |
| **Data readiness** | Required data unavailable, unstructured, or access unconfirmed | Data available, structured, API-accessible, schema confirmed |
| **Reversibility** | Decision is hard or impossible to reverse once acted on | Decision is trivially reversible with no downstream consequence |

### Delegation archetypes

| Archetype | Definition |
|-----------|------------|
| **FULLY_AGENTIC** | Agent executes and records without human review; exceptions auto-escalated |
| **AGENT_LED_WITH_OVERSIGHT** | Agent executes; human notified and can intervene within SLA; no pre-approval required |
| **HUMAN_LED_WITH_AGENT_SUPPORT** | Human decides; agent provides structured evidence, draft, or recommendation; human reviews before any output |
| **HUMAN_ONLY** | No agent involvement in the decision path; agent may assist with purely mechanical pre-processing |

### Confidence notation

- **High:** Scoring supported by direct scenario artefact or confirmed discovery finding
- **Medium:** Scoring supported by strong inference from scenario context
- **Low:** Scoring requires assumption; flag for discovery validation

---

## 2. Delegation Suitability Matrix

| Cluster ID | Task cluster | Rule clarity (1–5) | Exception volatility (1–5) | Risk sensitivity (1–5) | Data readiness (1–5) | Reversibility (1–5) | Composite (avg) | Archetype | Rationale | Confidence |
|------------|-------------|-------------------:|---------------------------:|----------------------:|--------------------:|--------------------:|----------------:|-----------|-----------|------------|
| C-01 | Submission normalization + completeness check (intake) | 5 | 5 | 2 | 3 | 5 | 4.0 | AGENT_LED_WITH_OVERSIGHT | Rules are entirely deterministic (required fields present/absent). Data readiness limited only by unconfirmed ScholarOne schema (U-01). Errors are trivially reversible — a flagged submission can be re-checked instantly. Risk is low because no editorial decision is made. | Medium |
| C-02 | Scope/fit deterministic checks — clear in/out via metadata | 4 | 4 | 3 | 3 | 4 | 3.6 | AGENT_LED_WITH_OVERSIGHT | Most scope signals (journal name in title, stated field, keyword match) are extractable. Edge rate is ~10%, but the deterministic majority can be handled with human spot-check. Data readiness pending schema confirmation. | Medium |
| C-03 | Scope/fit borderline routing + AE escalation | 2 | 2 | 4 | 2 | 2 | 2.4 | HUMAN_LED_WITH_AGENT_SUPPORT | Borderline scope requires judgment: is the industrial application claim substantive? Agent can prepare keyword-to-taxonomy evidence brief, but routing decision and AE consultation must be human-led. Reversibility is low — wrong routing wastes AE time on a borderline paper. | Medium |
| C-04 | Methodology systematic checks — structure and stated method extraction | 4 | 4 | 2 | 3 | 4 | 3.4 | AGENT_LED_WITH_OVERSIGHT | Checking for stated items (sample size, model specification, validation statement, reproducibility statement) is a structured completeness task. No editorial judgment exercised. Human reviews flags before acting. Data readiness depends on full-text access via ScholarOne. | Medium |
| C-05 | Methodology adequacy borderline judgment | 1 | 2 | 4 | 2 | 2 | 2.2 | HUMAN_ONLY | "Adequate" is not codifiable without a shared rubric (confirmed absent in discovery). Even with a rubric, the judgment of whether methodology fits the research question is expert-dependent. Inter-AE variance is a known live issue (BP-4). No safe role for agent beyond evidence packaging. | Medium |
| C-06 | Novelty evidence map generation (Crossref + reference extraction) | 4 | 3 | 2 | 3 | 4 | 3.2 | AGENT_LED_WITH_OVERSIGHT | Extracting contribution claims, running Crossref lookups, mapping references to claimed novelty — all are structured, automatable tasks. Agent produces the map; human interprets proximity. Rate-limit risk on Crossref API is manageable. No editorial decision made. | Medium |
| C-07 | Novelty borderline adjudication | 1 | 1 | 5 | 1 | 1 | 1.8 | HUMAN_ONLY | Novelty verdict requires field expertise and is explicitly policy-constrained per discovery minimum safe autonomy posture. BP-5 and BP-3 both confirm EiC involvement. Errors here (false desk-reject) damage author/field relationships; errors the other way (false accept) waste scarce reviewer resources. Irreversible once communicated. | High |
| C-08 | Similarity evidence packaging + threshold application | 4 | 3 | 3 | 4 | 3 | 3.4 | AGENT_LED_WITH_OVERSIGHT | Retrieving iThenticate score, identifying source documents, categorizing reuse type (self-citation, prior version, etc.) is structured. Agent packages evidence; human authorizes override or rejection. iThenticate is integrated (D3) though API/export format unconfirmed. | Medium |
| C-09 | Similarity override protocol | 2 | 2 | 5 | 3 | 2 | 2.8 | HUMAN_LED_WITH_AGENT_SUPPORT | Override decision (artefact 6.1) requires EiC judgment on whether reuse is legitimate. Agent can pre-populate override evidence dossier (source ID, reuse type, precedent templates) and BP-6 trigger. Human EiC/AE authorizes. High reputation/audit risk if override logic is auto-applied. | High |
| C-10 | AE workload visibility + reroute recommendation | 3 | 2 | 4 | 2 | 3 | 2.8 | HUMAN_LED_WITH_AGENT_SUPPORT | Workload visibility from AE Tracker is valuable but the data source has no API (D4 gap). Reroute recommendation is advisory only — artefact 6.2 confirms EiC makes informal reassignments outside topic map. Agent may surface visibility data but recommendation must be explicit human decision to protect topic-ownership norms. | Medium |
| C-11 | Decision rationale drafting (internal) | 3 | 3 | 2 | 3 | 4 | 3.0 | AGENT_LED_WITH_OVERSIGHT | Internal rationale memos (for AE/EiC record) are lower-stakes than author communications. Agent drafts structured rationale; AE edits and confirms. Template-driven. Errors correctable before finalization. | Medium |
| C-12 | Author-facing letter draft + guardrails | 2 | 2 | 5 | 3 | 1 | 2.6 | HUMAN_LED_WITH_AGENT_SUPPORT | Rejection letters are irreversible once sent. BP-7 and artefact 6.3 confirm EiC personally rewrites borderline novelty rejects. Agent generates tone-safe draft using approved language library; mandatory named human approval before any send. No exception to this constraint. | High |
| C-13 | Audit and override analytics | 4 | 4 | 2 | 3 | 5 | 3.6 | AGENT_LED_WITH_OVERSIGHT | Generating reports on override rates, desk-reject distributions, AE load patterns, and decision latency is a read/aggregate task. No editorial decision is made. Oversight required because reports inform governance decisions that EiC makes. Data readiness limited by current fragmentation (Slack/Excel/ScholarOne). | Medium |

---

## 3. Delegation Boundary Notes

- **Boundary 1 — Evidence vs. Verdict:** Agent tasks terminate at the boundary of evidence assembly. For S3 Novelty (C-06, C-07) and S4 override (C-08, C-09), the agent generates, organizes, and packages evidence. The verdict — "this paper is novel / not novel" — is never expressed by the agent. Evidence packs delivered to humans must end with blank "AE verdict:" and "Reasoning:" fields to reinforce this boundary. [SCENARIO/INFERRED]
- **Boundary 2 — Draft vs. Send:** Author-facing output (C-12) is HUMAN_LED_WITH_AGENT_SUPPORT regardless of how routine the case appears. The agent's role is to produce a draft that meets tone and policy guardrails. No mechanism should allow agent output to reach an author without a named human confirming the send action. This is non-negotiable given BP-7 and artefact 6.3 evidence. [SCENARIO]
- **Boundary 3 — AE Tracker data:** C-10 reroute recommendations are gated on governance confirmation that the AE Tracker (currently a private shadow artefact) may be read by an agent (see U-04 and discovery Q7). Until confirmed, the workload visibility feature should be treated as blocked. [INFERRED]

---

## 4. Anti-Pattern Check — Clusters That Are NOT Fully Agentic

The following clusters were explicitly evaluated and intentionally NOT assigned FULLY_AGENTIC status:

| Cluster | Why not fully agentic |
|---------|-----------------------|
| C-03 Scope/fit borderline routing | The borderline routing decision involves interpreting whether an industrial application claim is substantive — a contextual judgment that varies by sub-domain and cannot be codified into deterministic rules without a confirmed taxonomy (currently absent). Agent assistance reduces effort; human judgment remains the gate. |
| C-05 Methodology adequacy borderline | No published rubric exists. Inter-AE variance is a documented live issue. Auto-applying a threshold without expert confirmation could produce systematically inconsistent or unfair outcomes, harming author trust and journal reputation. |
| C-07 Novelty borderline adjudication | Explicitly excluded from agent scope in the discovery minimum safe autonomy posture. Errors are severe and irreversible (author/field relationship damage, reviewer waste). Field expertise required is not encodable. This is HUMAN_ONLY. |
| C-09 Similarity override protocol | Override of an advisory threshold requires EiC authority and audit-grade documentation. Auto-approving overrides would undermine the journal's quality gatekeeping function and create unresolvable audit gaps if a paper later faces plagiarism challenge. |
| C-10 AE workload reroute recommendation | Rerouting outside formal topic map is a politically sensitive action (artefact 6.2 — "don't tell anyone"). Autonomous routing decisions could create governance conflicts and AE relationship problems. Recommendation only; EiC decides. |
| C-12 Author-facing letter | Irreversibility and reputational stakes make this HUMAN_LED minimum. Agent assist is appropriate for draft generation; autonomous send is not acceptable under any circumstances in this scenario. |

---

## 5. Escalation Triggers Table

| Trigger ID | Trigger | Affected cluster(s) | Escalation owner | Required action | SLA/urgency |
|------------|---------|---------------------|-----------------|-----------------|-------------|
| ET-1 | Submission completeness check fails mandatory field | C-01 | Editorial Assistant | Return to author with specific field list; log in ScholarOne | Same day (intake SLA) |
| ET-2 | Scope determination is borderline after keyword-to-taxonomy check | C-02, C-03 | AE (topic-matched) | AE reviews agent scope evidence brief; confirms route within 2 business days | 2 business days |
| ET-3 | AE mailbox load exceeds 10 active assignments (BP-2) | C-10 | Prof. Eleanor Whittaker (EiC) | EiC reviews workload dashboard; makes formal reassignment decision; updates ScholarOne | 1 business day |
| ET-4 | Methodology adequacy borderline — agent flags multiple checklist gaps but no clear-fail verdict | C-04, C-05 | AE (assigned) | AE reads full paper section; decides reject or proceed with note | 3 business days |
| ET-5 | Novelty borderline — claim proximity to prior work is high but framing argument may distinguish (BP-5) | C-06, C-07 | AE + EiC consultation | AE and EiC review prior-work proximity map; joint decision within 5 business days | 5 business days |
| ET-6 | iThenticate similarity >15% with plausible self-citation (BP-6) — override protocol triggered | C-08, C-09 | Prof. Eleanor Whittaker (EiC) | EiC reviews override evidence dossier; confirms or denies override with documented rationale | 2 business days |
| ET-7 | Draft rejection letter requires borderline novelty wording — EiC rewrite trigger (BP-7, BP-3) | C-12 | Prof. Eleanor Whittaker (EiC) | EiC reviews and edits agent draft; approves final text; sends under own authority | 3 business days |
| ET-8 | ScholarOne API returns error or unexpected schema for any agent workflow step | C-01 through C-13 | Editorial Assistant + IT | Fall back to manual processing; log incident; raise with publisher IT within 4 hours | 4 hours (operational) |

---

## 6. Open Assumptions

- [ASSUMED] The methodology adequacy rubric does not exist as a written document. If a rubric exists and is confirmed in discovery, C-05 could shift from HUMAN_ONLY to HUMAN_LED_WITH_AGENT_SUPPORT.
- [ASSUMED] JASI has not adopted any formal AI governance policy. If a restrictive policy is confirmed (U-03), clusters C-06, C-08, C-11, C-12, and C-13 may require reclassification pending board approval.
- [INFERRED] iThenticate API/export format is accessible programmatically via ScholarOne integration. If access is read-only reports (no API), C-08 data readiness score drops to 2 and the cluster shifts to HUMAN_LED_WITH_AGENT_SUPPORT.
- [ASSUMED] The AE Tracker (Excel) is not currently readable by any system. If Eleanor confirms agent read access is acceptable (discovery Q7), C-10 data readiness rises from 2 to 3 and the cluster may shift to AGENT_LED_WITH_OVERSIGHT.
- [INFERRED] Composite scores are arithmetic averages of the five dimensions. A weighted model (e.g., giving Risk and Reversibility higher weight) could shift borderline clusters. The current equal-weight average is conservative; weighted scoring is a refinement pending stakeholder risk tolerance confirmation (U-05).
