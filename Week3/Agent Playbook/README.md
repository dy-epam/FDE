# Week 3 Agent Playbook — MedFlex Gate 3

Automation framework for generating Gate 3 deliverables (9 artifacts) for the MedFlex healthcare staffing engagement.

## Deliverables produced

| # | Artifact | Mode |
|---|----------|------|
| D1 | Problem framing & success metrics | Refine existing draft |
| D2 | Engagement intake & scope | Refine existing draft |
| D3 | Agentic solution architecture | Refine + finalise ADRs |
| D4a | Capability spec — Intake Parser Agent | Generate from architecture |
| D4b | Capability spec — Matching Agent | Generate from architecture |
| D5 | Build-loop response memo | Reformat from Wednesday exercise |
| D6 | Client feedback response | Generate from Marcus pushback |
| D7 | Validation plan | Generate from architecture + specs |
| D8 | Reflection document | Semi-guided generation |
| D9 | Self-spec build-loop reflection | Live-only (template prepared) |

## Directory roles

| Folder | Purpose |
|--------|---------|
| `specs/` | Single source of truth — artifact requirements, process, gate checks |
| `prompts/` | Agent execution instructions — reference specs, never redefine |
| `templates/` | Output scaffolds — section structure and table schemas only |
| `scripts/` | Bootstrap automation and validation |

## Design principle

`specs/` is the canonical authority. Prompts and templates reference specs rather than re-defining requirements. The orchestrator enforces sequencing and gate checks.

## Inputs required

1. **Discovery materials** — `Week3/discovery/` (transcript + synthesis)
2. **Existing drafts** — `Week3/specification-synthesis-loop/2026-05-13/` (D1–D3 and related Gate 3 specs for this run)
3. **Marcus pushback memo** — `Week3/discovery/Markus-feedback.md` (arriving Thursday)
4. **Build-loop exercise** — `Week3/deliverables/critique-pool/W3D3-BuilLoop-Exercise-Denis-Yakovlev.md`
5. **Scenario pack** — `from Teams/Week 3/Gate3-Participant-Pack.md`

## Review & fix cycle (secondary agent)

Structured findings and run-meta for **post-alignment** fixes live under:

`Week3/specification-synthesis-loop/2026-05-13/run-meta/`

- **`findings.jsonl`** — queue of issues (`id`, `status`, `resolution`, …)
- **`findings.events.jsonl`** — append-only audit trail
- **`orchestration-state.json`** / **`orchestration-events.jsonl`** — cycle state (same pattern as Week2 `specification-synthesis-loop`)

**Meta-prompt** (start another agent with this file):  
[`prompts/10-review-fix-cycle-meta-prompt.md`](prompts/10-review-fix-cycle-meta-prompt.md)
