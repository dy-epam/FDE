# CLAUDE.md — JASI Desk Review Assistant (Week 2 Scenario 6)

## Project context

This project designs an AI agent to assist editorial staff at JASI (academic journal) with desk-review triage across four work streams: Scope/Fit screening, Methodology adequacy check, Novelty assessment, and Similarity + writing-quality screen.

The agent is an **evidence-gathering and decision-support assistant**. It does not make final desk-reject or desk-accept decisions. All final decisions require named human approval.

## Methodology in use

ATX (Agentic Transformation) assessment methodology. All artefacts follow ATX phase structure:
- Phase 1: Discovery (`discovery/`)
- Phase 2: Cognitive Load Map (`01-cognitive-load-map.md`)
- Phase 3: Delegation Qualification (`02-delegation-suitability-matrix.md`)
- Phase 4: Candidate Prioritisation (`04-volume-value-analysis.md`)
- Agent Mapping: `03-agent-purpose-document.md`
- Assumptions/Unknowns: `05-assumptions-and-unknowns.md`
- Implementation sequencing: `06-implementation-plan.md`

## Hard constraints — do not violate

1. **No autonomous final decisions.** The agent may classify, score, and draft; it may not approve desk rejects, override similarity thresholds, or issue author-facing communications without named human sign-off.
2. **Policy dependencies block build.** Seven confirmed unknowns (U-01 through U-07 in `05-assumptions-and-unknowns.md`) must be resolved before building the affected modules. Do not invent policy text.
3. **Exception rate ≥ 20% triggers demotion.** If any stream's measured exception rate exceeds 20%, that stream reverts to evidence-only mode. Do not add autonomy before measuring.
4. **Audit trail is non-negotiable.** Every agent action must log: inputs used, checks run, confidence level, escalation reason. No production operation without a complete audit log.
5. **Scope policy is authoritative.** Do not infer scope boundaries from manuscript content alone. Retrieve from the approved scope policy document.

## Key assumptions (check before extending)

- ScholarOne API/event schema availability: **unconfirmed** (U-01) — do not design event-based analytics until schema is in hand.
- AI-use and data-retention governance policy: **unconfirmed** (U-03) — do not handle manuscript content in production until confirmed.
- AE Tracker integration model: **undecided** (U-04) — build routing logic against ScholarOne only until integration model is decided.
- Novelty threshold policy: **absent** (U-06) — novelty module must treat all novelty verdicts as requiring human adjudication until policy exists.

## What to build (Wave 1 scope only)

Build Phases 0–2 and Phase 5 per `06-implementation-plan.md`:
- Phase 0: policy closure steps (gather docs, do not proceed past this without them)
- Phase 1: event data model and audit trace
- Phase 2: Scope/Fit support module
- Phase 5: Similarity + writing-quality support module

Do not build Phases 3 (Methodology), 4 (Novelty), or 6 (HITL workflow expansion) until Wave 1 pilot data is available.

## What not to build

- Author-facing letter generation (out of scope for v1).
- Autonomous AE reassignment logic.
- Novelty final-verdict module (agent support for evidence gathering only).
- Any feature that requires confirmed unknowns U-01 through U-07 to be safe.

## File map

```
Week2_Scenario6/
├── CLAUDE.md                          ← this file
├── 01-cognitive-load-map.md           ← ATX Phase 2: JtD decomposition + micro-task inventory
├── 02-delegation-suitability-matrix.md ← ATX Phase 3: suitability gate + V×V scores
├── 03-agent-purpose-document.md       ← ATX Agent Mapping: purpose, KPIs, activity catalog,
│                                          autonomy matrix, system inventory, context engineering
├── 04-volume-value-analysis.md        ← ATX Phase 4: V×V grid, economics, feasibility, waves
├── 05-assumptions-and-unknowns.md     ← 8 assumptions + 7 confirmed unknowns + validation queue
├── 06-implementation-plan.md          ← 8-phase build sequence with dependency map
└── discovery/
    ├── discovery-session-prompt.md    ← structured stakeholder simulation + question bank
    └── discovery-session-result.md    ← full session output including ATX scoring draft
```

## Tone and output standards for agent-generated artefacts

- Rationale drafts must cite the specific evidence spans they are based on.
- Confidence labels must accompany every non-deterministic output.
- Escalation recommendations must state the escalation reason explicitly.
- All outputs must be internally consistent with the constraints in this file.
