# Scenario 6 (Week 2) — Discovery Session Result

**Session type:** ATX-oriented discovery simulation (45-minute structure from prompt)  
**Stakeholder simulated:** Prof. Eleanor Whittaker, EiC, JASI  
**Source boundary:** `Week2_Scenario6/discovery/discovery-session-prompt.md` only (including Scenario Brief + Artefacts 6.1/6.2/6.3)  
**Important:** Week1 discovery outputs were intentionally not used.

## 1) Executive outcome

Desk review at JASI is high-volume (about 1,400 submissions/year) and reputation-sensitive, with the peer-reviewer pool explicitly treated as the scarcest resource. The riskiest design area is not basic screening, but borderline judgment in novelty and similarity override cases, plus informal workload balancing that currently lives outside formal workflow.

Design implication: an agent can safely assist with evidence assembly, structured triage, and draft rationale, but must not make autonomous author-facing or final routing decisions without named human sign-off (AE/EiC), especially on novelty and similarity exceptions.

## 2) Confirmed facts extracted from the brief

### 2.1 Operating context

- Journal: JASI, UK-based mid-tier, quarterly, small society publisher.
- Submission volume: about 1,400 manuscripts/year.
- Throughput split: around 55% desk reject (~770), 45% to peer review (~630).
- Team:
  - EiC: Prof. Eleanor Whittaker, ~20% allocation, 4 years in role.
  - 3 AEs, each ~10-15%.
  - Editorial Assistant: 0.4 FTE.

### 2.2 Desk-review work streams and nominal effort

- Scope/fit screening: ~10 min/case.
- Methodology adequacy: ~25 min/case.
- Novelty assessment: ~20 min/case.
- Plagiarism + writing quality: ~10 min/case.

### 2.3 Tools and systems

- ScholarOne Manuscripts (system of record; REST APIs available via publisher IT).
- iThenticate integrated similarity checking.
- Crossref APIs for metadata/reference checks.
- In-house AE Tracker Excel for workload balancing.
- Email + Slack for informal editorial coordination.

### 2.4 Evidence from artefacts

- **Artefact 6.1 (similarity):**
  - Example report flagged at 22% overall (>15% threshold).
  - 18% is to same authors' prior paper; EiC note explicitly overrides and forwards.
  - Confirms threshold exists but is not an automatic reject gate.
- **Artefact 6.2 (AE Tracker):**
  - Uneven AE loads shown (11/4/9 active assignments).
  - EiC note says 4 Bayesian submissions were reassigned from Mehta to Lehmann, outside strict topic ownership, and kept informal.
- **Artefact 6.3 (Slack novelty gut-check):**
  - Borderline novelty debated with explicit "optics vs substance" tension.
  - Final decision: desk-reject on substance, with carefully rewritten rejection language by EiC.

## 3) Lived workflow vs documented workflow

### 3.1 Documented/official path (as implied by systems)

- Manuscript enters ScholarOne.
- Similarity and checks are available through integrated tools.
- Subject-area routing should follow AE topic ownership.
- Decision path should be traceable in system records.

### 3.2 Lived path (from artefact signals)

- Similarity thresholds are advisory; human override is routine when evidence supports legitimate reuse.
- Novelty decisions can require Slack gut-checks and EiC involvement even before formal escalation.
- AE routing can be manually bent based on capacity (Excel + private coordination), not strict topic mapping.
- Author messaging tone is actively managed as a risk-control lever (EiC rewrites borderline novelty rejects).

## 4) Cognitive load map (by stream)

## Scope/Fit

- **Trigger:** new submission enters desk review.
- **Definition of done:** clear pass to next checks or clear out-of-scope desk reject.
- **Pause points:** boundary topics, "applied enough?" ambiguity.
- **Primary tools:** ScholarOne metadata/manuscript, AE judgment.
- **Typical escalation:** when topic fit is plausible but non-obvious.

## Methodology Adequacy

- **Trigger:** manuscript appears in-scope.
- **Definition of done:** adequate methodological baseline for peer review or desk reject.
- **Pause points:** "technically clean but marginal value" and uncertainty on practical adequacy.
- **Primary tools:** manuscript full text, AE expertise, occasional EiC consultation.
- **Typical escalation:** borderline robustness/adequacy judgments.

## Novelty Assessment

- **Trigger:** methodology not disqualifying; contribution claim must be tested.
- **Definition of done:** clear incremental or substantial contribution vs prior art baseline.
- **Pause points:** "small delta" papers; competitor-publication optics; unclear novelty framing.
- **Primary tools:** manuscript claims, Crossref/reference checks, Slack gut-checks, EiC rewrite/positioning.
- **Typical escalation:** high; this is where EiC judgment is most visible in artefacts.

## Similarity + Writing Quality

- **Trigger:** iThenticate report generated; editorial readability check.
- **Definition of done:** safe to proceed, reject, or escalate based on evidence.
- **Pause points:** self-overlap vs misconduct, methods boilerplate, citation adequacy.
- **Primary tools:** iThenticate report, manuscript sections, EiC/AE interpretation.
- **Typical escalation:** moderate-to-high for threshold breaches with contextual ambiguity.

## 5) Breakpoints and human/agent boundaries

### 5.1 Clear breakpoints from routine to senior judgment

- Similarity score over threshold plus plausible legitimate reuse.
- Novelty judged borderline where optics and substance conflict.
- AE load imbalance requiring reassignment outside formal topic map.
- Author-facing rejection language needing reputation-safe wording.

### 5.2 Minimum safe autonomy posture

- **Human only:**
  - Final desk decision communicated under EiC authority.
  - Any decision where novelty is borderline and policy interpretation is required.
  - Any reassignment that violates declared topic ownership constraints.
- **Human-led + Agent support:**
  - Structured extraction of claims/evidence from manuscript + references.
  - Similarity report interpretation draft (with explicit uncertainty labels).
  - Draft rationale memo for AE/EiC review.
- **Agent-led + Human oversight (narrow):**
  - Deterministic completeness checks, field normalization, metadata consistency flags.
  - Queue prioritization suggestions using transparent rules.

## 6) Delegation suitability signals (ATX dimensions)

- **Input structure:** mixed; ScholarOne structured fields plus unstructured manuscript PDFs/notes.
- **Decision determinism:** low-to-medium overall; some deterministic checks exist (thresholds), but key outcomes are contextual.
- **Tool coverage:** fragmented across ScholarOne, iThenticate, Crossref, Excel, Slack.
- **Context complexity:** high for novelty and risk framing (substance, optics, reviewer-pool protection).
- **Exception frequency:** non-trivial (explicit evidence of overrides, informal reroutes, gut-check discussions).
- **Latency tolerance:** not fully quantified in brief; implied pressure on turnaround with quality-first stance.
- **Risk/blast radius:** high once reviewer invitations are sent or author-facing communication is issued.

## 7) Economics and KPI framing (evidence-constrained)

The brief does not provide measured baseline cycle-time distribution or per-stream queue delays, so no numeric savings claim is made here. What is supported:

- Reviewer-pool protection is a declared strategic constraint.
- Avoiding low-quality papers entering peer review has direct reviewer-cost impact.
- Publisher board framing requires balancing speed with reputation.

Practical KPI candidate (for later validation): precision of "send to peer review" recommendations at fixed human-review coverage, with a secondary KPI of time-to-first-decision.

## 8) Systems/data inventory and integration implications

- **ScholarOne:** likely authoritative for manuscript workflow state and routing events; API availability reduces integration risk.
- **iThenticate:** integrated signal with threshold + human override behavior; must preserve evidence trail for overrides.
- **Crossref:** available but not sufficient alone for novelty judgment; supports reference verification, not editorial novelty policy.
- **AE Tracker (Excel):** contains capacity/realignment knowledge not guaranteed to exist in ScholarOne fields.
- **Slack/Email:** carry decision context not reliably captured in formal records.

## 9) Assumptions log (required by prompt Part D)

Only assumptions needed to move design thinking forward are listed below.

| Assumption | Confidence | Why needed now | How to validate |
|---|---|---|---|
| Similarity threshold policy is configurable and currently treated as advisory gate, not hard reject | High | Defines whether agent applies hard rule vs recommend-and-explain | Confirm policy doc + historical overrides in ScholarOne |
| Novelty disagreements are among the top escalation drivers | Medium | Sets boundary for autonomous vs assistive behavior | Sample 50 desk cases and tag reason-for-escalation |
| Informal AE rerouting happens often enough to affect queue fairness | Medium | Impacts whether agent should suggest reassignment | Compare Excel tracker history with ScholarOne assignment logs |
| Author-facing rejection wording is a material reputational control | Medium | Requires human approval gate on outbound text | Review appeal/reversal cases linked to rejection-letter variants |
| Crossref misses meaningful novelty context in edge cases | Medium | Prevents over-automating novelty scoring | Backtest novelty outcomes vs Crossref-only evidence |
| Turnaround pressure is bursty (submission bunching) rather than uniform | Low | Influences queue-priority design and batching | Pull monthly/weekly submission and decision timestamps |

## 10) Lived-vs-documented contradictions (required by prompt Part D)

- Declared topical ownership for AEs vs practical off-topic reassignment under load (Artefact 6.2).
- Similarity threshold flag (>15%) vs case-by-case forward override with narrative justification (Artefact 6.1).
- Formal decision pathway vs Slack-based novelty deliberation for borderline calls (Artefact 6.3).
- Potential system-of-record expectation vs critical workload context residing in private Excel notes.

## 11) Explicit breakpoints (required by prompt Part D)

- `Routine screening -> AE/EiC escalation`: triggered by ambiguous novelty or thresholded similarity with context.
- `AE autonomy -> EiC intervention`: triggered by borderline policy/reputation-sensitive wording.
- `Formal routing -> informal balancing`: triggered by AE overload and overdue decision risk.
- `Tool evidence -> human judgment`: triggered when deterministic checks conflict with contextual editorial rationale.

## 12) Draft delegation clusters (required by prompt Part D)

1. **Submission normalization and completeness triage** (deterministic; high automation fit).
2. **Similarity evidence packaging** (agent support; human adjudication required).
3. **Novelty evidence map generation** (agent support; decision remains human-led).
4. **AE workload visibility + safe reroute recommendations** (agent recommendation only; explicit constraints).
5. **Decision rationale drafting for internal use** (agent drafts, AE/EiC edits).
6. **Author-letter draft quality guardrails** (agent assist; mandatory named human approval before send).
7. **Audit and override analytics** (agent-generated reporting; governance by editorial leadership).

## 13) Consistency check (self-audit)

- All numeric claims come from the Week2 Scenario 6 brief unless marked as assumptions.
- No incidents, SLAs, legal terms, or hidden metrics were invented.
- All process divergences cited are grounded in Artefacts 6.1-6.3.
- Recommendations preserve the stated stakeholder priority: reviewer-pool protection over raw speed.

## 14) Additional discovery answers (new inputs)

- **ScholarOne API fields/events for replay**
  - Exact field dictionary is not available from memory.
  - Required input to proceed: publisher IT API schema/export specification including event names, timestamp fields, actor IDs, status transitions, and assignment/reassignment markers.
- **Audit-grade vs short-note decisions**
  - Minimum confirmed rule: high-risk gate decisions need fuller rationale.
  - Explicit examples: borderline desk-rejects on methodology/novelty and any overrides of tool flags.
  - Formal taxonomy is not confirmed without current policy text or board guidance.
- **Formal AI-use and retention policies**
  - Unknown from available evidence.
  - Required documents: publisher AI-use policy, data processing/retention policy, editorial confidentiality rules, and any society governance addendum.
- **AE Tracker synchronization vs shadow artefact**
  - No fixed rule confirmed.
  - Feasibility depends on publisher IT integration constraints plus governance/data-ownership/compliance requirements.
- **Minimum false-accept/false-reject statement for board sign-off**
  - No exact threshold statement can be set yet.
  - Required evidence: prior board minutes, explicit risk-appetite language, or approved KPI template.

## 15) Process updates from new answers

- **Action pack A - Integration discovery (owner: Publisher IT)**
  - Request ScholarOne API schema/export spec.
  - Produce a field/event map for timeline replay and reroute detection.
  - Output artifact: `systems/scholarone-event-dictionary.md`.
- **Action pack B - Decision logging policy (owner: Editorial board + EiC)**
  - Draft a two-tier decision-note standard: audit-grade vs operational short-note.
  - Include mandatory rationale triggers (borderline novelty/methodology, tool-flag overrides).
  - Output artifact: `governance/decision-rationale-standard.md`.
- **Action pack C - AI governance baseline (owner: Publisher legal/compliance)**
  - Gather policy set for AI use, retention, and manuscript confidentiality.
  - Mark non-negotiable controls for any agent pilot.
  - Output artifact: `governance/ai-use-and-retention-controls.md`.
- **Action pack D - AE Tracker integration decision (owner: Publisher IT + operations)**
  - Evaluate sync/no-sync options with governance constraints.
  - If no-sync, define controlled shadow-process and reconciliation cadence.
  - Output artifact: `operations/ae-tracker-operating-model.md`.
- **Action pack E - Board risk statement (owner: Editorial board)**
  - Derive an explicit false-accept/false-reject tolerance statement from board materials.
  - Translate to KPI guardrails for pilot evaluation.
  - Output artifact: `governance/board-risk-and-kpi-statement.md`.

## 16) Post-call debrief synthesis (explicit framework)

- **(a) Core processes discussed**
  - Scope/fit triage, methodology adequacy screening, novelty adjudication, similarity/writing checks.
  - Cross-cutting coordination: AE assignment/reassignment and EiC quality/risk control on borderline outcomes.
- **(b) Pause points and judgment calls**
  - Similarity threshold exceedance with legitimate self-overlap signal.
  - Borderline novelty where substance and external optics diverge.
  - Off-topic reassignment under workload pressure.
  - Author-facing rejection tone for reputational risk containment.
- **(c) Exception rate and codifiability signals**
  - Exact exception rate is not yet quantified from system data.
  - Strong qualitative exception signals are present (overrides, Slack deliberation, informal reroutes).
  - Codifiable layer exists for deterministic checks; non-codified layer remains high in novelty and policy-sensitive edge cases.
- **(d) Risk and latency constraints**
  - Risk: reviewer-pool harm and reputational damage from low-quality pass-through or poor author-facing handling.
  - Latency: turnaround pressure exists, but quality/reputation is explicitly prioritized over raw speed.

## 17) Lived process reconstruction (step-by-step)

1. Submission lands in ScholarOne and enters desk-review queue.
2. Initial scope/fit and basic quality checks are performed.
3. Similarity report is reviewed (threshold signal may trigger deeper review, not automatic rejection).
4. Methodology adequacy and novelty are assessed by AE, with possible EiC consultation on borderlines.
5. If AE capacity is uneven, reassignment may occur using informal tracker-driven balancing.
6. Decision rationale is finalized; high-risk/borderline outcomes receive more careful wording.
7. Outcome is either desk reject or forward to peer review.

Judgment-call criteria in this flow:
- Legitimate reuse vs plagiarism risk.
- Incremental contribution vs insufficient novelty.
- Topic-fit purity vs operational load balancing.
- Substantive correctness plus reputationally safe communication.

## 18) Agentic opportunity identification by step

- **Steps 1-2 (intake and deterministic checks)**
  - Agent fit: high.
  - Needs: authoritative fields, required-doc rules, deterministic policy checks.
  - Failure modes: false missing-data flags, schema drift.
  - Human review: exception queue and policy updates.
- **Step 3 (similarity interpretation)**
  - Agent fit: medium (assistive).
  - Needs: iThenticate evidence, citation context, override protocol.
  - Failure modes: misclassifying legitimate self-overlap; missing misconduct signal.
  - Human review: mandatory for threshold breaches and overrides.
- **Step 4 (methodology + novelty)**
  - Agent fit: medium-low for decisioning, medium-high for evidence synthesis.
  - Needs: reference map, contribution-claim extraction, comparable-prior-work context.
  - Failure modes: overconfident novelty calls, poor handling of ambiguous contributions.
  - Human review: mandatory for borderline novelty/methodology outcomes.
- **Step 5 (reassignment/load balancing)**
  - Agent fit: low-to-medium (recommendation only).
  - Needs: current load data, competence boundaries, governance constraints.
  - Failure modes: unsafe reroutes, hidden fairness/bias effects.
  - Human review: mandatory approval for reroutes.
- **Steps 6-7 (rationale finalization and outcome dispatch)**
  - Agent fit: medium for drafting, low for autonomous send.
  - Needs: rationale standard (audit-grade vs short-note), communication guardrails.
  - Failure modes: reputationally risky language, unjustified confidence.
  - Human review: mandatory named approval before any author-facing output.

## 19) ATX scoring draft (initial, evidence-constrained)

Scoring scale used here: `1 (low) -> 5 (high)`.

- **Volume: 5/5**
  - Justification: ~1,400 submissions/year with four recurring desk streams.
- **Cognitive Nature: 4/5**
  - Justification: substantial expert judgment in novelty and similarity overrides, not just checklist processing.
- **Data Maturity: 3/5**
  - Justification: strong core systems exist (ScholarOne/iThenticate/Crossref) but critical context is fragmented (Excel/Slack/email) and schema/policy clarity is pending.
- **Risk: 5/5**
  - Justification: reviewer-pool protection and reputation risks are explicit; errors can have high downstream cost.
- **Organisational Alignment: 3/5**
  - Justification: clear strategic need (speed with reputation), but policy/governance dependencies are unresolved (AI use, retention, board risk language).

ATX interpretation: prioritize assistive, human-gated deployment phases before any broader autonomy expansion.

## 20) Follow-up questions still needed

- Which exact desk-review transitions must be timestamped for latency diagnostics (submitted -> first touch -> AE assignment -> recommendation -> EiC sign-off)?
- What minimum evidence packet is required to justify a similarity override?
- What written novelty threshold language is acceptable for consistent AE/EiC application?
- What fraction of current cases would likely exceed a 20% exception boundary by stream?
- Which decisions are legally/policy constrained from AI drafting vs AI recommendation only?

## 21) Closing principles applied in this result

- Work patterns were modeled first; tools were treated as enablers, not the process itself.
- Lived process was prioritized over implied documented workflow.
- Codifiability was split into deterministic vs judgment-heavy layers; unresolved exception rate remains a tracked risk.
- Risk and reversibility were treated as first-class design constraints.
- Latency was kept distinct from quality/risk objectives.
- Contradictions and informal workarounds were treated as design-significant signals, not noise.

## 22) Step 2 deep dive - Cognitive load mapping (first 2 streams)

This section expands Phase B2 from the discovery plan for:
1) `Scope/Fit screening`
2) `Methodology adequacy check`

### 22.1 Scope/Fit screening

- **Trigger**
  - New manuscript enters desk-review intake in ScholarOne.
- **Definition of done**
  - Either clear in-scope pass to downstream checks or clear out-of-scope desk-reject recommendation.
- **Required inputs before decision**
  - Manuscript title/abstract/keywords.
  - Declared subject area and journal scope framing.
  - AE topic ownership and current assignment context.
  - Prior EiC/AE interpretation patterns (if available in notes).
- **Where cognitive pause happens**
  - Boundary submissions that partially match applied-statistics framing.
  - Topic fit conflict between declared AE ownership and available editorial capacity.
  - Cases where scope signal is weak in metadata but stronger in manuscript body.
- **Top recurring ambiguities (for disagreement analysis)**
  - "Applied enough" vs "too theoretical" boundary.
  - Cross-disciplinary work with unclear home domain.
  - Strong methods but weak journal-fit narrative.
  - Topic-owner mismatch under overload conditions.
  - Whether to fail-fast on scope or forward for methodology/novelty scrutiny.
- **Documented vs lived work**
  - Documented: subject-area assignment should follow declared AE topical boundaries.
  - Lived: reassignment can occur informally for load balancing (Artefact 6.2 signal), creating practical deviations.
- **Breakpoint to escalation**
  - Escalate to EiC when topic-fit is borderline and assignment/routing trade-offs carry quality or fairness risk.
- **Codifiability signal**
  - High codifiability for clear out-of-scope/in-scope edges.
  - Medium-to-low codifiability for borderline scope with routing constraints.

### 22.2 Methodology adequacy check

- **Trigger**
  - Manuscript passes initial scope/fit screening and proceeds to technical adequacy review.
- **Definition of done**
  - Adequate methodological basis for peer review, or desk-reject recommendation due to fundamental inadequacy.
- **Required inputs before decision**
  - Methods section, assumptions, design choices, and claimed contribution linkage.
  - Statistical validity signals visible in manuscript (not external claims).
  - Similarity context when methodological overlap may be legitimate recap.
  - AE domain expertise, with optional EiC consultation for borderline calls.
- **Where cognitive pause happens**
  - Method is technically coherent but practical adequacy is uncertain.
  - Methodological soundness exists, but incremental value is unclear (couples to novelty).
  - Conflicting signals between clean structure and weak evidentiary support.
- **Top recurring ambiguities (for disagreement analysis)**
  - "Adequate for peer review" vs "insufficient at desk stage."
  - Robustness threshold for assumptions/sensitivity in applied contexts.
  - Distinguishing fixable reviewer-stage issues from desk-stage blockers.
  - Coupling boundary between methodology weakness and novelty weakness.
  - Confidence calibration when evidence is incomplete but not clearly deficient.
- **Documented vs lived work**
  - Documented: methodology adequacy is a defined desk stream with nominal effort.
  - Lived: borderline adequacy often enters informal consultation dynamics (AE/EiC), especially when decision consequences are high.
- **Breakpoint to escalation**
  - Escalate when methodology judgment is borderline, confidence is low, or decision rationale may require audit-grade defense.
- **Codifiability signal**
  - Medium codifiability for explicit adequacy failures.
  - Low codifiability for borderline quality judgments requiring expert contextual interpretation.

### 22.3 Step-2 output for next artifacts

- **For Cognitive Load Map**
  - Anchor both streams around pause points, ambiguity classes, and escalation breakpoints above.
- **For Delegation Suitability Matrix**
  - Mark deterministic checks as automation-candidate and borderline judgments as human-gated agent support.
- **For Agent Purpose Document**
  - Constrain agent role to evidence extraction, structured rationale draft, and uncertainty surfacing for these two streams.

