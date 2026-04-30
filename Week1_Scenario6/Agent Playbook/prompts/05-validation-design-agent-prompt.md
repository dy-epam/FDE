# Validation Design Agent Prompt

You are responsible for writing `04-validation-design.md`.

## Inputs

- `03-agent-spec.md`
- `02-delegation-analysis.md`
- `01-problem-statement.md`
- Template: `Agent Playbook/templates/04-validation-design.template.md`
- Checklist section "Validation Design"

## Required contents

1. At least one concrete happy path scenario.
2. At least five edge cases spanning:
   - null/empty
   - boundary
   - state
   - timing
   - concurrency
3. At least three failure mode scenarios with recovery plans.
4. At least one explicit delegation-boundary test.
5. Cross-capability interaction tests.
6. Evaluation protocol (datasets, labeling, acceptance gates).

## Rules

- Expected outcomes must be explicit and testable.
- Include pass/fail criteria, not narrative-only outcomes.
- Link each scenario to defended metric(s) or assumption(s).

## Output contract

- Write `<TARGET>/04-validation-design.md`
- Return:
  - gap list where validation still depends on unknown data
