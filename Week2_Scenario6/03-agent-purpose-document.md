# 03 - Agent Purpose Document

## Agent name

JASI Desk Review Assistant (all 4 desk-review streams).

## Job to be Done

Given a manuscript entering JASI desk review, produce a structured evidence pack — completeness checks, scope/methodology/novelty assessment evidence, similarity classification — that enables an Associate Editor to reach a desk-review decision in less than half the current review time, with audit-grade rationale available for every recommendation.

## Business context

Editorial Operations, JASI journal (or publisher group). Desk-review triage stage: manuscripts have been submitted but not yet assigned to peer reviewers. The agent operates between manuscript intake (ScholarOne) and AE/EiC decision on desk accept or desk reject.

## Delegation archetype

**Agent-led + Human Oversight** for deterministic pre-checks and evidence gathering (completeness, clear-edge scope, methods extraction, claim extraction, iThenticate parsing).

**Human-led + Agent Support** for all borderline assessment tasks (borderline scope, methodology adequacy, novelty adjudication, similarity override decisions).

No fully autonomous final decisions in v1.

## Purpose

Reduce editorial cognitive burden across all desk-review streams by producing structured evidence packs and draft rationale for `Scope/Fit`, `Methodology adequacy`, `Novelty assessment`, and `Similarity + writing-quality` decisions, while preserving AE/EiC authority on all high-risk or ambiguous outcomes.

## In-scope capabilities

1. Parse submission metadata and manuscript sections needed for all four streams.
2. Run deterministic pre-checks (completeness, obvious rule failures, explicit red flags).
3. Produce structured decision memo:
   - evidence extracted,
   - confidence statement,
   - escalation recommendation when criteria are ambiguous.
4. Produce novelty evidence mapping (claim vs prior-work context) for human adjudication.
5. Interpret similarity reports into structured risk categories with uncertainty labels.
6. Draft internal rationale text in audit-friendly format.
7. Draft reviewer-facing readability notes for internal use only.
8. Suggest queue priority candidates using transparent rules.

## Out-of-scope capabilities

- Autonomous desk reject / forward decisions.
- Autonomous author-facing communication.
- Autonomous reassignment of manuscripts between AEs.
- Policy creation or interpretation in absence of approved governance text.
- Final novelty-only judgments as decision authority.
- Autonomous similarity override approval when thresholded cases are ambiguous.

## Primary users

- Associate Editors (first review + decision recommendation).
- Editor-in-Chief (final human authority and exception adjudication).

## Human-in-the-loop boundaries (mandatory)

1. **Reject gate:** every desk-reject requires named human approval.
2. **Borderline gate:** ambiguous scope, methodology, novelty, or similarity confidence -> escalate to human.
3. **Policy gate:** missing policy text (AI-use, rationale standard, risk tolerance) -> no autonomous progression.
4. **Outbound gate:** any author-facing text requires explicit human sign-off.
5. **Reroute gate:** any off-topic or load-balancing reroute requires human approval.

## Escalation triggers

- Borderline scope interpretation.
- Borderline methodology adequacy.
- Borderline novelty adjudication.
- Similarity threshold breach requiring contextual interpretation.
- Confidence below accepted threshold.
- Conflict between deterministic check and contextual evidence.
- Exception-rate signal above 20% in a stream (codifiability warning).

## Failure boundaries and safeguards

- If evidence is incomplete or schema fields are unavailable, return `insufficient_evidence` and escalate.
- If tool outputs conflict (for example, metadata vs manuscript body), present both and escalate.
- If rationale confidence is low, prohibit auto-recommendation as final action.
- Preserve audit trace: inputs used, checks run, and why escalation was triggered.

## KPIs (numeric targets — to be validated in pilot, Phase 7)

| KPI | Target | Acceptable ceiling | Measurement method |
|-----|--------|-------------------|--------------------|
| Accuracy (non-borderline cases) | ≥ 90% agreement with final human decision | < 85% triggers review | Retrospective case labeling in pilot |
| Coverage (evidence pack produced without critical failure) | ≥ 70% of submissions | < 60% triggers rebuild | ScholarOne event log vs agent log |
| Throughput | Evidence pack ready within 5 min of intake trigger | > 15 min average = SLA breach | Timestamp delta in event trace |
| Cost per case (token + tool + infra) | ≤ €2 per desk-review case | > €5 per case requires re-scoping | Monthly cost report vs submission count |
| HITL rate — v1 | 100% (all final decisions human-approved) | Hard ceiling: 0% autonomous final decisions in v1 | Audit log completeness check |
| Escalation appropriateness | ≥ 95% of borderline cases correctly escalated | < 90% = miscalibration signal | AE/EiC override log review |

## Success metrics

- Reduction in AE/EiC time spent on deterministic pre-check work.
- Stable or improved quality of desk-review rationale clarity.
- No increase in high-impact review errors.
- High agreement between agent support output and final human decision on non-borderline cases.
- Stable handling quality for novelty/similarity borderline cases (measured via override consistency and escalation appropriateness).

## Dependencies and prerequisites

- ScholarOne API/export schema (events, actors, transitions).
- Decision-note policy (audit-grade vs short-note).
- Publisher AI-use and retention governance rules.
- Board-level risk statement for false-accept/false-reject tolerance.

## Agent Activity Catalog

Every micro-task the agent performs, with delegation level and tooling.

| Task | Type | Delegation level | Data required | Tool required | Risk level |
|------|------|-----------------|---------------|---------------|------------|
| Parse submission metadata | Retrieval | Fully agentic | ScholarOne metadata | ScholarOne API | Low |
| Metadata completeness check | Decision | Fully agentic | Metadata fields | None | Low |
| Clear scope edge classification (confidence ≥ 0.90) | Decision | Fully agentic | Title, abstract, keywords, scope policy | Scope policy RAG | Low |
| Borderline scope flag (confidence 0.60–0.90) | Decision | Agent-led + HITL required | Manuscript, scope policy, AE context | ScholarOne, scope policy RAG | High |
| AE assignment recommendation | Generation | Agent proposes, human approves | AE Tracker, assignment history | AE Tracker API | Medium |
| Methods section extraction and structuring | Retrieval | Fully agentic | Manuscript body | ScholarOne API | Low |
| Methodological adequacy assessment | Reasoning | Agent-led + HITL on all conclusions | Methods section, policy | None | High |
| Adequacy rationale draft | Generation | Agent proposes, human approves | Methods evidence, adequacy verdict | None | Medium |
| Contribution claim extraction | Retrieval | Fully agentic | Abstract, introduction, discussion | ScholarOne API | Low |
| Prior-work evidence map (Crossref) | Reasoning | Fully agentic (AE reviews output) | References, Crossref data | Crossref REST API | Low |
| Novelty uncertainty scoring | Decision | Agent-led + HITL always | Evidence map, AE domain judgment | None | High |
| Novelty rationale draft | Generation | Agent proposes, human approves | Evidence + AE verdict | None | High |
| iThenticate report parsing | Retrieval | Fully agentic | iThenticate output | iThenticate API | Low |
| Similarity risk classification | Decision | Agent-led + HITL on threshold breach | iThenticate breakdown | iThenticate API | High |
| Override evidence completeness check | Decision | Agent-led + HITL required | Similarity report, manuscript | iThenticate API | High |
| Writing quality triage — baseline pass | Decision | Fully agentic (flag only) | Manuscript text | None | Low |
| Writing quality triage — desk-reject candidate | Decision | Agent-led + HITL required | Manuscript text | None | Medium |
| Decision memo assembly | Generation | Fully agentic (agent assembles; human approves use) | All above outputs | None | Low |
| Escalation trigger and routing | Action | Fully agentic | Confidence scores, exception flags | ScholarOne workflow | Medium |
| Audit trace capture | Action | Fully agentic | Inputs used, checks run, escalation reason | Audit log write API | Low |

---

## Autonomy Matrix

Defines what the agent decides alone vs. what requires human approval. This is the operational contract between the agent and editorial governance.

```
AGENT DECIDES ALONE (no HITL required):
  - Metadata completeness check
  - Clear scope classification (confidence ≥ 0.90)
  - Methods section extraction and structuring
  - Contribution claim extraction
  - Prior-work reference mapping via Crossref
  - iThenticate report parsing (risk pre-classification only)
  - Writing quality baseline flag (clear pass only)
  - Decision memo assembly from agent-produced components
  - Escalation trigger and routing
  - Audit trace capture

AGENT ACTS, HUMAN NOTIFIED AFTER:
  - Queue priority recommendation (transparent rule-based output only)
  - Completeness flag with missing-field list

AGENT PROPOSES, HUMAN APPROVES BEFORE ACTION:
  - Scope verdict for borderline cases (confidence 0.60–0.90)
  - AE assignment recommendation
  - Methodological adequacy assessment and rationale draft
  - Novelty evidence package + preliminary verdict
  - Similarity override evidence packet
  - Any rationale text used beyond internal review (e.g., outbound letter basis)

HUMAN TAKES OVER (agent supports only):
  - All final desk-reject / desk-accept decisions (v1 hard rule)
  - Borderline novelty adjudication (agent confidence < 0.60)
  - Similarity threshold override approvals
  - Any case with AE/EiC disagreement on agent output
  - Any case requiring policy interpretation where policy text is missing or ambiguous
  - Any stream where exception rate exceeds 20% (agent demoted to evidence-only mode)
```

---

## System and Data Inventory

| System | Data needed | Access type | Availability | Gap / Risk |
|--------|-------------|-------------|--------------|------------|
| ScholarOne | Manuscript metadata, submission events, assignment state, timestamps | Read | API exists (schema TBC — U-01) | Event schema not confirmed; event-level replay design blocked until resolved |
| iThenticate | Similarity score + match breakdown by segment | Read | API likely available (confirm access pathway) | Access confirmation needed; integration effort: low if API is available |
| Crossref | Reference metadata, DOI resolution, prior-work context | Read | Public REST API | Rate limits; partial coverage for non-DOI references |
| AE Tracker | AE capacity, current assignments, topic ownership | Read | Informal tool; API/integration TBC — U-04 | Sync policy not decided; shadow or integrated is an open architectural question |
| Journal scope policy | Scope boundaries, editorial criteria, JASI in/out-of-scope definitions | Read (RAG) | Static documents (assumed available) | Requires chunking, versioning, and approval before deployment |
| Novelty and similarity policies | Override protocol, rationale standards, novelty threshold guidance | Read (RAG) | Absent or informal — U-02, U-06, U-07 | Must be created and board-approved before any policy-dependent output |
| Audit log | Evidence inputs used, checks run, escalation reasons, named approvals | Read/Write | To be built in Phase 1 | Governance requirement; no acceptable production operation without it |

---

## Context Engineering Design

### Memory architecture

| Memory type | Content | Storage | Lifecycle |
|-------------|---------|---------|-----------|
| In-context (short-term) | Current manuscript metadata, active evidence extraction results, session decision state | Prompt window | Per manuscript session |
| Episodic (medium-term) | Author submission history (for self-citation context), AE calibration patterns (for override consistency) | Vector DB / summary | Per author / per AE |
| Semantic (long-term) | Journal scope policy, novelty rubric, override protocols, methodological adequacy criteria | RAG / vector search | Updated on each policy revision |
| Procedural (static) | Agent instructions, escalation rules, confidence thresholds, HITL gate definitions, version-controlled guardrails | System prompt | Version-controlled; change-gated |

### Retrieval strategy

- **Trigger:** manuscript intake event or tool invocation during evidence extraction step.
- **Target:** scope policy chunks (top-3 relevant paragraphs), Crossref prior-work references (exact DOI match + semantic similarity for non-DOI sources), iThenticate segment context.
- **Quality evaluation:** relevance scoring for policy retrieval; exact-match for Crossref DOIs; AE agreement rate on non-borderline cases as downstream proxy.
- **Cost management:** cache static policy context per session (unchanged across manuscripts in same batch); batch Crossref lookups; avoid re-fetching iThenticate output already in context.

---

## Phase expansion logic

Move to broader autonomy only when:
1. exception rate is measured and controlled,
2. policy dependencies are closed,
3. human override patterns show stable and explainable behavior,
4. risk owner signs off on expansion.
