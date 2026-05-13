# Operator Runbook — Week 3 Gate 3

## Scenario

**MedFlex** — US healthcare staffing agency. 200 employees, 5-state region.
CEO Marcus Reyes wants to 10x revenue ($14M → $200M) without 10x-ing coordinators.
8 coordinators make ~120 manual matching decisions/day. Time-to-fill: 4.2 hours.

## Working directory

```
C:\Dev\FDE
```

## Target folder

```
Week3/deliverables/gate3
```

## How to start a run

1. Ensure discovery materials exist in `Week3/discovery/`
2. Ensure existing drafts exist in `Week3/specification-synthesis-loop/2026-05-13/` (01, 02, 03)
3. Ensure Marcus pushback memo is at `Week3/discovery/Markus-feedback.md`
4. Run bootstrap: `.\Week3\Agent Playbook\scripts\bootstrap-playbook.ps1 -TargetFolder "Week3\deliverables\gate3"`
5. Validate: `.\Week3\Agent Playbook\scripts\validate-bootstrap.ps1 -TargetFolder "Week3\deliverables\gate3"`
6. Start orchestrator agent with prompt `prompts/00-orchestrator-master-prompt.md`

## Friday timed execution (3.5 hours, 13:30–17:00 CET)

Suggested agent-assisted time allocation:

| Window | Activity | Agent role |
|--------|----------|------------|
| 0–15 min | Re-orient: re-read Thursday submission + Marcus memo | Operator reads; agent summarises key deltas |
| 15–60 min | D4 — capability specs (heaviest) | Agent generates both specs from architecture |
| 60–85 min | D5 — build-loop response | Agent reformats Wednesday exercise into memo |
| 85–115 min | D6 — client feedback + D3 finalisation | Agent drafts D6 from pushback memo |
| 115–140 min | D7 — validation plan + D2 finalisation | Agent generates validation plan |
| 140–165 min | D9 — self-spec reflection (run Claude Code live) | Operator runs live; agent captures output |
| 165–185 min | D8 — reflection + D1 polish | Agent assists with honest self-assessment |
| 185–210 min | Final consistency pass | Agent runs consistency reviewer |

## Operator responsibilities

- Resolve escalations from the orchestrator (ambiguities, missing inputs)
- Confirm architectural decisions that affect D4 scope
- Run Claude Code live for D9 (cannot be pre-generated)
- Final read-through before 17:00 submission
- Do NOT edit artifacts directly during agent runs — use the orchestrator

## Pre-flight checklist

- [ ] Discovery results complete (`discovery/discovery-results.md`)
- [ ] Interview transcript available (`discovery/Interview transcript MedFlex CEO Marcus.md`)
- [ ] Marcus pushback memo received (`discovery/Markus-feedback.md`)
- [ ] Thursday specs submitted and available (`Week3/specification-synthesis-loop/2026-05-13/01-*.md`, `02-*.md`, `03-*.md`)
- [ ] Wednesday exercise complete (`deliverables/critique-pool/W3D3-BuilLoop-Exercise-Denis-Yakovlev.md`)
- [ ] Gate3-Participant-Pack.md accessible for reference

## Critical constraints

- D5 references Cascade Public Libraries, NOT MedFlex
- D6 must address Marcus's personalised pushback point-by-point
- D9 must be done live during the gate (30-minute window, one of two D4 specs)
- D4 specs share a single glossary — not two separate glossaries
- ADRs require alternatives, consequences, AND revisitation conditions
- Out of scope (hard boundary): hospital portal, nurse mobile app, pricing engine, CE renewal
