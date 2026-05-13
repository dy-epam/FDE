# 06 — Discovery Questions for Main Stakeholder
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Primary stakeholder: Prof. Eleanor Whittaker, Editor-in-Chief, JASI
> Source material: enriched_scenarios.md (Scenario 6), discovery-session-result.md, files 01–05
> Author: ATX Stage 6 synthesis

---

## 1. Prioritized Questions Table

| Priority | Question ID | Question | Why it matters | Design decision affected | Expected answer range | Default assumption if unanswered |
|----------|------------|---------|---------------|--------------------------|----------------------|----------------------------------|
| 1 | Q1 | What exact ScholarOne API events and fields are available for reading manuscript state (including full-text access) and writing workflow state and audit records back? Can we obtain the full API field dictionary? | This is the single highest-priority technical blocker. Without the field dictionary, A1 (claim extraction) and all downstream activities (A3–A9) cannot be safely built. Building against assumed schema creates expensive rework risk. | Whether A1 is buildable in Wave 2, or whether a manual extraction fallback must be designed. Also determines A9 audit trail write path (D1 risk R1, R2). Gap G1. | Full API doc available; full-text via XML endpoint; write-back available for workflow notes field. OR: Read-only API; full-text PDF only; write-back restricted. | [ASSUMED] Full-text read available; write-back via workflow notes field. Do not begin A1 build until confirmed. |
| 2 | Q5 | Has the publisher or JASI editorial board adopted, rejected, or not yet considered any policy governing AI use in editorial workflows — including AI-generated draft text appearing in internal editorial records or author-facing letters? | A restrictive AI governance policy could block the entire pilot or restrict the agent to non-drafting activities only (removing A8 from scope). An unclear policy means uncertainty that could halt deployment even after build completes. | Entire agent scope — could remove A8 rationale template drafting and restrict A4 flag generation. Could require board approval before pilot launch. U-03. | No policy exists yet → proceed with disclosure-based approach. Policy in progress → align agent design with emerging policy. Restrictive policy already → major scope reduction required. | [ASSUMED] No formal policy exists; Eleanor has authority to pilot with appropriate disclosure. Do not deploy A8 without confirming. |
| 3 | Q6 | What is your explicit risk tolerance, Eleanor? If you had to prioritize: is a false-accept (a low-novelty paper enters peer review and wastes a reviewer's time) worse than a false-reject (a genuinely novel paper gets desk-rejected because evidence assembly missed the contribution)? | This directly sets the evidence pack confidence thresholds, the escalation trigger sensitivities, and the KPI targets (K3, K4). A false-accept-averse posture means lower flag thresholds (more flags, more escalations). A false-reject-averse posture means higher thresholds (fewer flags, more passes to peer review). The publisher mandate "your peer reviewers are your scarcest resource" suggests false-accept aversion, but this needs explicit confirmation. | K3 target for false-accept rate; A4/A5 flag trigger thresholds; E4 escalation trigger sensitivity; overall evidence pack design philosophy. U-05. | False-accept is worse (protect reviewers) → lower thresholds, more escalations. False-reject is worse (protect authors/field relationships) → higher thresholds, fewer interruptions. Equal concern → calibrate on baseline data first. | [INFERRED] False-accept is worse, based on publisher mandate. Provisional flag thresholds set on that basis; revise if Eleanor disagrees. |
| 4 | Q3 | Is there any written novelty threshold language that the editorial board has approved for consistent AE and EiC application — for example, a definition of "sufficient contribution" or examples of what passes and fails the novelty bar? | If approved language exists, A8 rationale templates can incorporate it as pre-approved stubs, dramatically improving the quality and consistency of borderline rejection letters. If no language exists, A8 must be limited to structural templates (blank fields only) — any novelty framing would be the agent's own language, which is unapproved. Approved language also enables A4 flag calibration against a stated standard. | A8 template content (can include language stubs or not); A4 flag vocabulary (can reference approved standard or not). Gap G6, U-02. | Written guidelines exist in editorial handbook → A8 can include language stubs. No written standard → A8 limited to structural template; editorial board agenda item required. Partial/informal notes → Eleanor reviews and formalizes. | [ASSUMED] No written standard exists. A8 designed as structural-template-only (blank fields) pending confirmation. |
| 5 | Q4 | Which desk-review decisions at JASI are policy-constrained from any AI involvement — for example, are there categories of decision where the publisher or Eleanor requires the decision to be entirely human-originated, with no AI-generated input? Does "AI recommendation" count as prohibited if an AE makes the final call? | This defines the outer boundary of the agent's scope. If "AI recommendation" is prohibited even in internal evidence packs, A4 (flag generation) may be restricted. If AI-generated draft text in internal records is prohibited, A8 is out of scope regardless of Q5's governance policy outcome. If only author-facing output is restricted, current design is compliant. | Whether A4 and A8 are in scope at all; whether the evidence pack format must be redesigned to avoid any language that could be interpreted as a "recommendation." | Author-facing only restricted → current design compliant. Internal drafts also restricted → A8 removed from scope; A4 redesigned as data-only (no flag labels, just scores). All AI input prohibited → pilot requires governance exception. | [ASSUMED] Author-facing is the primary restriction; internal evidence packs are permissible with appropriate disclosure. Confirm before build. |
| 6 | Q2 | What is the minimum evidence required to justify a similarity override in the editorial record — must the EiC document a specific rationale, or is a brief margin note (as in artefact 6.1) sufficient? Is there a formal override form or just informal notation? | This defines the content requirements for the C-09 override dossier (A7 pack content for similarity overrides) and the A9 audit record format. If a formal override form is required, the agent must populate it. If a margin note is sufficient, the agent generates a structured prompt and the EiC types briefly. Also determines whether current practice (margin note) is audit-grade or needs to be upgraded. | C-09 design; A7 evidence pack override section; A9 audit record format. Gap G2. U-02. | Formal override form required → agent must populate structured form template. Brief documented rationale sufficient → agent generates rationale prompt; EiC completes in free text. Current practice is sufficient → preserve margin-note approach with agent pre-populating evidence |
| 7 | Q7 | Is the AE Tracker a personal tool that you own and manage, or does the publisher consider it an editorial governance record? If it's personal, would you be comfortable with an agent reading it to surface workload visibility? If yes, what data from it would be appropriate to include in a workload dashboard vs. what must stay private? | C-10 (AE workload visibility) is entirely blocked until this question is answered. The artefact 6.2 note ("Don't tell anyone") suggests the Tracker contains sensitive informal coordination that Eleanor has not formally disclosed to the board. Unauthorized agent access could expose this coordination. But if Eleanor authorizes read access and defines what is shareable, C-10 becomes buildable. | Whether C-10 can be built at all; if yes, what data the workload dashboard can display; whether informal rerouting data is in-scope or must be excluded. U-04. Gap G3. | Personal, not authorized → C-10 blocked permanently; workload visibility requires alternative data source (ScholarOne only, with limited view). Eleanor authorizes with boundaries → C-10 buildable with defined field restrictions. Eleanor authorizes fully → C-10 can include full capacity + reroute data. | [ASSUMED] Not authorized for agent access. C-10 classified as blocked pending Q7 answer. |
| 8 | Q8 | What is the minimum decision-note standard for borderline desk-rejects — is there a distinction between an "audit-grade" decision record (full rationale) and a "short note" (brief code + one-line reason)? Who needs to be able to reconstruct the decision if a rejected author disputes it? | This defines the A9 audit record schema and the A8 rationale template detail level. If borderline rejects require full audit-grade rationale, A8 must produce a comprehensive template. If short notes are sufficient for most cases, A8 can be lighter. Also determines whether the current audit store (apparently informal) needs to be upgraded to a structured system. | A8 template depth; A9 audit record schema; D6 audit store design. Gap G2, G6. | Full audit-grade required for all desk-rejects → comprehensive A8 template mandatory; formal audit store required. Short note sufficient for clear-cut cases, full rationale for borderlines → tiered design; agent classifies case type before selecting template. No standard currently → define with Eleanor in this session. | [ASSUMED] No formal standard currently; borderline rejects receive fuller notes informally. Design for tiered templates: clear-case short note + borderline full rationale. |
| 9 | Q9 | What fraction of current S3 (novelty) cases would you estimate involve a genuinely borderline judgment — where you or an AE spend significant deliberation time vs. clear-accept or clear-reject cases? Has anyone tracked the exception rate? | If the borderline rate is >25% of S3 cases, the ATX suitability gate for S3 as an agent-supported stream is at risk. High exception rates mean the agent's deterministic evidence assembly has limited value (human deliberation dominates the time cost regardless). Low exception rates mean the agent can handle the vast majority of cases with lightweight evidence packs and reserve full deliberation for the flagged minority. | S3 delegation archetype validation (if exception rate >30%, C-06 should remain HUMAN_LED_WITH_AGENT_SUPPORT not AGENT_LED); K4 flag threshold calibration; evidence pack design philosophy. | <10% borderline → evidence packs add high value; current design is correct. 10–25% borderline → evidence packs add value; design correct; monitor closely. >25% borderline → reconsider whether A4 flag generation is premature; deliberation may dominate and agent adds less value than projected. | [ASSUMED] 10–20% borderline rate. Design calibrated on this assumption; revise if actual rate is higher. |
| 10 | Q10 | Which exact timestamps are required for latency diagnostics — specifically, what marks the start and end of the desk-review window for a submission? Is it: submitted → first human touch → AE assignment → AE recommendation → EiC sign-off → decision communicated? Which of these are currently tracked in ScholarOne? | This defines which KPI measurement points are available in ScholarOne vs. which must be inferred or added. If AE assignment timestamp is not tracked, K2 (AE review time per case) cannot be measured without adding a new ScholarOne field. Also determines whether the 20 min/case estimate for S3 is currently measurable or is an informal estimate. | K1, K2, K7 measurement design; whether KPI baselines can be established from historical ScholarOne data or require new data collection. | All timestamps tracked natively → KPIs measurable from ScholarOne history; strong baseline available. Some timestamps missing → need to add workflow events; baseline must be estimated for missing intervals. Most timestamps informal → significant data infrastructure gap; KPI measurement requires new tracking implementation. | [ASSUMED] Submission + decision timestamps tracked; AE-specific touch times not tracked. K2 requires new AE time-logging mechanism or estimation from workflow state durations. |

---

## 2. Delegation Boundary Deep-Dive

### Deep-dive 1: Novelty evidence vs. novelty recommendation — where exactly is the line for Eleanor?

**Question:** If the agent generates a flag labeled "SMALL_DELTA_RISK" with specific citation evidence, is that within Eleanor's acceptable boundary for agent assistance? Or does any label that sounds evaluative cross into "recommendation" territory, even if the human makes the final call?

**If answer A (labels are acceptable — this is just structured evidence):**
The current design is confirmed. A4 flag vocabulary can include evaluative labels ("SMALL_DELTA_RISK", "RESTATEMENT_RISK") as named pattern categories, as long as each flag is accompanied by the specific evidence that triggered it and there is no verdict. AE reviews flags as data points, not conclusions. The agent design proceeds as documented in file 04.

**If answer B (any evaluative label is a recommendation — must be data-only):**
A4 must be redesigned as a data-only output: proximity scores, reference overlap counts, venue/year metadata. No flag labels. The AE draws their own conclusions from the raw data. This is more conservative and places more interpretive burden on the AE. A8 rationale templates must also be stripped of any pre-populated language that characterizes the novelty position. Significant A4/A8 redesign required.

**Implication for file 02 archetypes:** If answer B, C-06 (Novelty evidence map generation) shifts from AGENT_LED_WITH_OVERSIGHT to HUMAN_LED_WITH_AGENT_SUPPORT because the human must do more interpretive work on raw data rather than reviewing pre-structured flags.

---

### Deep-dive 2: AE Tracker access — if Eleanor authorizes, what data is shareable vs. what stays private?

**Question:** If Eleanor confirms the agent can read the AE Tracker, is all data readable (including informal rerouting records and overdue counts), or only the headline numbers (active assignment counts)?

**If answer A (all data readable — full transparency to agent):**
C-10 can be built with full fidelity: workload dashboard shows active + overdue + rerouted assignments per AE. The reroute recommendation engine can see informal realignments and factor them into suggestions. This maximizes the value of C-10 and allows Eleanor to formalize her informal coordination. Risk: the "don't tell anyone" coordination (artefact 6.2) becomes visible to any system that reads the Tracker, which may change Eleanor's willingness to be fully transparent about rerouting.

**If answer B (only headline numbers — informal data excluded):**
C-10 shows active assignment counts only. No rerouting data, no overdue flags, no informal coordination visible. Dashboard is useful as a workload signal but cannot inform reroute recommendations that account for the real capacity picture. This is the more likely outcome given artefact 6.2. Design C-10 for this scenario as the default.

**Implication for file 02 archetypes:** C-10 archetype (HUMAN_LED_WITH_AGENT_SUPPORT) is stable in both scenarios. The difference is in data completeness, not archetype.

---

### Deep-dive 3: Author-facing letter restriction — is the restriction on AI-generated content, or on unsupervised send?

**Question:** Is Eleanor's concern about author-facing letters specifically that AI-generated text reaches an author, or that any letter goes out without named human review? Would she accept an agent-drafted letter that Eleanor personally edits, or does she want letters to originate from humans entirely?

**If answer A (concern is unsupervised send — human edit + approval is sufficient):**
The current A8 design is confirmed. Agent generates draft using tone-safe language library and approved stubs; Eleanor (or AE for standard cases) edits and approves. This is HUMAN_LED_WITH_AGENT_SUPPORT for C-12. High efficiency gain for standard cases; EiC bottleneck only for borderline-novelty rejects (per artefact 6.3).

**If answer B (concern is AI-generated text itself — even with human edit, agent-originated draft is unacceptable):**
A8 must be restructured: instead of a draft letter, the agent produces a structured decision summary for the human to compose from. The human writes the letter; agent provides the factual scaffolding. Less efficiency gain, but respects Eleanor's constraint. C-12 shifts to HUMAN_ONLY with agent-support limited to evidence supply, not text generation.

**Implication for file 04 A8:** If answer B, A8 is redesigned as a "decision facts sheet" rather than a draft letter template. Autonomy level remains PROPOSES+HUMAN APPROVES but the nature of what is proposed changes.

---

## 3. Systems/Data Constraints Deep-Dive

### Deep-dive 1: ScholarOne API — read vs. write, and full-text availability

**Question:** Does the ScholarOne REST API provide (a) full-text read in machine-parseable format (XML/JSON), (b) write-back to workflow state and notes fields, and (c) event subscriptions (webhooks or polling) for workflow state changes?

**If answer A (full API — read + write + events):**
The agent architecture is fully viable as designed. A1 ingests via full-text XML read. A7 delivers evidence pack via ScholarOne notification. A9 writes audit records via workflow notes API. Event subscriptions trigger A1 automatically when submissions enter S3 queue. All activities in file 04 are buildable pending schema confirmation.

**If answer B (read-only API, PDF-only full text, no events):**
Major redesign required. A1 must use PDF parsing (significantly lower reliability than XML). A9 must use an external audit store (D6 build required). Queue triggering must use scheduled polling (higher operational complexity, increased latency). Evidence pack delivery cannot use ScholarOne native notification. Feasibility score for S3 (file 03) must be revised downward. Wave 2 timeline extends.

**Implication for file 03 sensitivity check:** This is the single most consequential technical discovery answer. If answer B is confirmed, rerun scoring with S3 feasibility at 1.0 and evaluate whether S2 becomes the more viable primary target.

---

### Deep-dive 2: Crossref coverage — is it sufficient for JASI's submission profile?

**Question:** What is the approximate distribution of JASI submissions by sub-field (industrial quality control, process statistics, supply chain analytics, etc.)? And does Eleanor have a sense of whether the citations in typical submissions tend to be well-indexed in Crossref vs. including significant conference proceedings, technical reports, or grey literature?

**If answer A (citations predominantly from established statistics/engineering journals — high Crossref coverage expected):**
Crossref is sufficient as primary reference data source. K5 target (≥80% match rate in ≥80% of packs) is achievable. A2/A3 are reliable. Minor manual supplementation needed only for unusual cases.

**If answer B (significant citations from grey literature, working papers, industry technical reports — lower Crossref coverage expected):**
Crossref is insufficient as sole reference source. Agent must be designed with explicit coverage gap handling: surface unmatchable references as a distinct list; AE performs manual lookup for flagged items before relying on A3 proximity map. K5 target must be lowered. A4 flags must account for the possibility that missing prior works (not in Crossref) are the actual novelty risk — a harder problem.

**Implication for file 04 KPI K5 and file 04 failure mode F2:** If answer B, both K5 target and F2 mitigation must be significantly strengthened.

---

## 4. 10-Minute Live Clarification Round Shortlist (Top 5)

These are the five questions that must be answered in a 10-minute live session with Eleanor if no other time is available. Ordered by decision-blocking impact:

1. **Q1 — ScholarOne API availability:** "Can we get the ScholarOne API field dictionary from your publisher IT contact? Specifically, we need to know whether full-text XML is readable via API and whether we can write workflow notes back programmatically." *(Buildability gate — entire Wave 2 depends on this)*

2. **Q5 — AI governance policy:** "Has the publisher or editorial board put any AI use policy in place — even informally? Are you aware of any restrictions on AI-generated content appearing in internal editorial records?" *(Scope gate — could restrict A8 or entire pilot)*

3. **Q6 — Risk tolerance (false-accept vs. false-reject):** "The publisher's mandate says reviewer time is the scarcest resource. If you had to choose: is it worse for us to miss a low-novelty paper and waste a reviewer's time, or to desk-reject a genuinely novel paper and miss a contribution? This determines how sensitive our evidence flags are." *(KPI and threshold design gate)*

4. **Q7 — AE Tracker authorization:** "The AE Tracker — is that something you'd be comfortable with an agent reading to show workload signals? We're not planning to make AE routing decisions automatically, just surface a dashboard. What would and wouldn't be appropriate to include?" *(C-10 feature gate)*

5. **Q3 — Novelty threshold language:** "Does any written definition of 'sufficient novelty' exist that AEs or the board has agreed on — even informally in an editorial handbook? Or is it entirely judgment-based?" *(A8 content gate — determines whether agent can include any novelty framing in templates)*

---

## 5. Notes — Questions Excluded as Too Generic

The following questions were considered and excluded because they do not change a specific design decision — they are information gathering without architectural consequence:

1. **"What is your biggest pain point in the desk-review process?"** — Excluded because the scenario already identifies the pain points (S3 novelty burden, AE overload, rejection letter quality). This would produce confirmation of known information rather than decision-sensitive new information. The targeted questions above are already scoped to the specific pain points.

2. **"How long have you been using ScholarOne?"** — Excluded because system tenure does not affect agent design. What matters is the current API capability, not how long the journal has used it.

3. **"How do AEs feel about using AI tools in general?"** — Excluded because AE sentiment is relevant to change management (a downstream concern) but does not change the architecture of the agent. The agent design is already Human_Led for all judgment-intensive tasks regardless of AE sentiment.

4. **"What would success look like for this project in 12 months?"** — Excluded as too open-ended. Success criteria are defined in file 04 KPI framework. If Eleanor has a specific success metric in mind that contradicts the KPI framework, that would be discovered through the more targeted Q6 (risk tolerance) and Q9 (exception rate) questions rather than an open success-definition question. A high-level success question is better suited to a project kick-off meeting, not a 10-minute design-sensitive discovery round.
