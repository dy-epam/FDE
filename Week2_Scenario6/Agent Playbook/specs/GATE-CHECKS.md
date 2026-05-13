# Gate Checks - Week 2 Playbook

This file defines pass/fail checks used by the orchestrator.

## Global quality gates

1. Statements are concrete and testable.
2. No unresolved TODO placeholders in final artifacts.
3. Claims are tagged when inferred/assumed.
4. Cross-artifact consistency requirements from `specs/ARTIFACT-SPEC.md` hold.
5. Stage and gate decisions are logged in `run-meta/orchestration-state.json` and `run-meta/orchestration-events.jsonl`.
6. No later stage is attempted after a failed gate until the failed stage passes.

## Stage gates

### Pre-flight bootstrap gate

- Required folders exist: `run-meta/`.
- Required files exist:
  - `01-cognitive-load-map.md`
  - `02-delegation-suitability-matrix.md`
  - `03-volume-value-analysis.md`
  - `04-agent-purpose-document.md`
  - `05-system-data-inventory.md`
  - `06-discovery-questions.md`
  - `CLAUDE.md`
- Bootstrap validation script exits successfully.

### Cognitive load map gate

- At least 2 streams are deeply decomposed.
- Zones and breakpoints are explicit.
- Lived-work mismatches are documented.

### Delegation suitability gate

- All major clusters are scored.
- Archetype assigned with rationale per cluster.
- Explicit anti-pattern check included.

### Volume x value gate

- All 4 streams evaluated.
- Primary target and runner-up are justified.
- Weighting assumptions are transparent.

### Agent purpose gate

- KPI, autonomy matrix, escalation triggers, and failure modes are present.
- Scope boundaries and non-goals are clear.

### System/data inventory gate

- Required systems and data dependencies are mapped.
- Legacy billing batch-export constraints are addressed.
- Critical gaps include mitigation path.

### Discovery questions gate

- Questions are design-sensitive and decision-changing.
- Each question includes impact rationale and expected answer range.

### CLAUDE.md gate

- Links to all generated artifacts are valid paths.
- Workflow guardrails are explicit.
- Escalation behavior is defined.

### Consistency gate

- No critical contradiction across `01-06` and `CLAUDE.md`.
- Any reviewer conditions are fully closed.

## Final pass criteria

Run passes only when all stage gates pass and all required deliverables exist.
