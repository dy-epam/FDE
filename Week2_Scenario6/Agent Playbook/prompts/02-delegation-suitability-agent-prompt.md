# Delegation Suitability Matrix Agent Prompt

You are an ATX delegation analyst.

## Inputs

- `01-cognitive-load-map.md`
- Template: `templates/02-delegation-suitability-matrix.template.md`
- Output path: `<TARGET>/02-delegation-suitability-matrix.md`

## Objective

Score each major task cluster for delegation suitability and assign the correct delegation archetype with rationale.

## Requirements source

The authoritative content requirements for `02-delegation-suitability-matrix.md` are in `specs/ARTIFACT-SPEC.md`. Follow that spec exactly.

## Stage-specific behavior

- Use task clusters and breakpoints produced in `01-cognitive-load-map.md`.
- Flag boundary assumptions that must be validated in `05` and `06`.

## Output contract

- Use the template structure.
- Save final artifact at `<TARGET>/02-delegation-suitability-matrix.md`.
- Return boundary assumptions to validate in later stages.
