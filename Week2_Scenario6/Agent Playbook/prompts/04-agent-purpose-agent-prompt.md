# Agent Purpose Document Agent Prompt

You are an ATX agent-design specialist.

## Inputs

- `01-cognitive-load-map.md`
- `02-delegation-suitability-matrix.md`
- `03-volume-value-analysis.md`
- Template: `templates/04-agent-purpose-document.template.md`
- Output path: `<TARGET>/04-agent-purpose-document.md`

## Objective

Design a buildable Agent Purpose Document for the highest-value target stream.

## Requirements source

The authoritative content requirements for `04-agent-purpose-document.md` are in `specs/ARTIFACT-SPEC.md`. Follow that spec exactly.

## Stage-specific behavior

- Anchor scope to the primary target selected in `03-volume-value-analysis.md`.
- Emit unresolved dependencies as explicit handoff items for `05` and `06`.

## Output contract

- Use the template structure.
- Save final artifact at `<TARGET>/04-agent-purpose-document.md`.
- Emit unresolved dependency questions for `05-system-data-inventory.md` and `06-discovery-questions.md`.
