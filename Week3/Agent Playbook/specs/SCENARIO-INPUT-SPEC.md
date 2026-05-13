# Scenario Input Specification — MedFlex Gate 3

## Scenario identity

- **Scenario**: MedFlex Healthcare Staffing — AI-Native Matching System
- **Client**: MedFlex (US healthcare staffing agency, Series B)
- **CEO**: Marcus Reyes
- **Gate**: Gate 3 — End-to-End AI-Native Engagement

## Input sources

### Primary scenario text

Source: `from Teams/Week 3/Gate3-Participant-Pack.md`

The full scenario description is embedded in the participant pack. Key operational facts are confirmed in discovery materials.

### Discovery materials (authoritative for operational detail)

| File | Role |
|------|------|
| `Week3/discovery/discovery-results.md` | Synthesis of confirmed facts, contradictions, open questions |
| `Week3/discovery/Interview transcript MedFlex CEO Marcus.md` | Raw interview with Marcus Reyes (role-play) |

### Existing specification drafts (D1–D3 baseline)

| File | Deliverable |
|------|-------------|
| `Week3/specification-synthesis-loop/2026-05-13/01-problem-framing.md` | D1 — Problem framing & success metrics |
| `Week3/specification-synthesis-loop/2026-05-13/02-intake-scope.md` | D2 — Engagement intake & scope |
| `Week3/specification-synthesis-loop/2026-05-13/03-architecture.md` | D3 — Agentic solution architecture |

### Marcus pushback memo (D6 input — arriving Thursday)

Path: `Week3/discovery/Markus-feedback.md`

This is a personalised pushback memo generated from the Thursday interim submission. It will contain specific challenges to decisions made in D1–D3. Each point must be addressed in D6.

### Build-loop exercise (D5 input)

Path: `Week3/deliverables/critique-pool/W3D3-BuilLoop-Exercise-Denis-Yakovlev.md`

The completed Cascade Public Libraries diagnosis exercise. D5 reformats this into a formal response memo.

## Normalised runtime contract

Before stage 1, the orchestrator must resolve:

| Field | Value |
|-------|-------|
| `scenario_name` | MedFlex Healthcare Staffing |
| `scenario_id` | W3-MedFlex |
| `target_folder` | `Week3/deliverables/gate3` |
| `discovery_folder` | `Week3/discovery` |
| `specs_folder` | `Week3/specification-synthesis-loop/2026-05-13` |
| `exercise_file` | `Week3/deliverables/critique-pool/W3D3-BuilLoop-Exercise-Denis-Yakovlev.md` |
| `pushback_file` | `Week3/discovery/Markus-feedback.md` |

## Pre-flight quality checks

The orchestrator must verify before proceeding:

1. Discovery synthesis contains at least 3 confirmed contradictions
2. Existing D1–D3 drafts are substantive (not stubs)
3. Architecture defines at least 2 LLM agents with clear scope boundaries
4. Build-loop exercise classifies all 8 signals
5. Pushback memo exists and contains addressable points (skip D6 prep if missing — flag for operator)
