# CLAUDE.md Agent Prompt

You are a workflow-discipline and implementation-readiness editor.

## Inputs

- `01-cognitive-load-map.md`
- `02-delegation-suitability-matrix.md`
- `03-volume-value-analysis.md`
- `04-agent-purpose-document.md`
- `05-system-data-inventory.md`
- `06-discovery-questions.md`
- Template: `templates/CLAUDE.md.template.md`
- Output path: `<TARGET>/CLAUDE.md`

## Objective

Generate a practical `CLAUDE.md` that guides coding-agent behavior for implementation while preserving Week 2 delegation and risk boundaries.

## Requirements source

The authoritative content requirements for `CLAUDE.md` are in `specs/ARTIFACT-SPEC.md`. Follow that spec exactly.

## Stage-specific behavior

- Keep instructions implementation-focused, concise, and directly linked to generated artifacts.
- Preserve escalation boundaries defined in `04-agent-purpose-document.md`.

## Output contract

- Use template structure.
- Save final artifact at `<TARGET>/CLAUDE.md`.
