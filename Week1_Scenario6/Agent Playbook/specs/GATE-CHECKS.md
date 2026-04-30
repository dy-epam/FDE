# Gate Checks

This is the internal pass/fail gate list for the playbook.

## Global quality gates

1. Statements are testable and concrete.
2. No ambiguous wording without explicit thresholds.
3. Every conditional has explicit outcome.
4. No untracked TODO in core artifacts.
5. Cross-artifact consistency is preserved.
6. Gate decisions are recorded in `run-meta/orchestration-state.json` and `run-meta/orchestration-events.jsonl`.
7. No later stage is attempted after a failed gate until the failed stage records a subsequent `PASS`.

## Stage gates

### Pre-flight bootstrap gate

- Required folders exist: `discovery/`, `build-loop/iteration-1/`, `run-meta/`.
- Required files exist: `01-06` core artifacts and `discovery/discovery-session-prompt.md`.
- `run-meta/orchestration-state.json` records `PRE_FLIGHT_BOOTSTRAP` as `PASS`.
- `run-meta/orchestration-events.jsonl` contains the bootstrap attempt event.

### Discovery gate

- Includes constraints, risks, unknowns, and source tagging.
- Includes unresolved questions with suggested owner.
- Customized discovery prompt is saved at `discovery/discovery-session-prompt.md`.

### Problem statement gate

- Metrics are defined with baseline/target/measurement.
- Out-of-scope is explicit.
- Metric hierarchy exists.

### Delegation gate

- Each process step has delegation label.
- Escalation logic is explicit (trigger, owner, next action).
- Human decision boundaries are preserved where required.

### Agent spec gate

- Entity model complete and consistent.
- State machine complete and valid.
- Decision logic deterministic.
- Integration contracts complete.
- Governance and guardrails explicit.

### Validation gate

- >=1 happy path.
- >=5 edge cases.
- >=3 failure modes.
- delegation-boundary test present.

### Assumptions gate

- All unresolved items are represented.
- Assumption statuses and owners are present.
- Prioritized next validation queue is present.

### Consistency gate

- No critical contradictions across `01-06`.
- Open conditions from reviewer are closed.

### Implementation plan gate

- `06-implementation-plan.md` exists and is complete.
- Features are sequenced with explicit dependency rationale.
- Each iteration has entry and exit gates.
- Feature-to-validation traceability is explicit.
- Iteration risks are linked to assumptions (`A*`).

### Build-loop gate

- Iteration folder `build-loop/iteration-<k>/` contains `prompt`, `output`, `diagnosis`, `fix`.
- `prompt.md` instructs the builder to implement the selected feature/slice from `06-implementation-plan.md` for that iteration (first iteration: normally first P0 / I1 scope).
- `prompt.md` is the only build prompt path passed to Codemie (no `src/build-prompt.md` or other duplicate).
- `CLAUDE.md` exists at the target pack root before the Codemie coding-agent invocation; it links to `01`–`06` and discovery and does not duplicate long spec content (use `Agent Playbook/templates/CLAUDE.md.template.md`).
- Gap categories are applied.
- Rerun evidence confirms closure.
- Evidence comes from real build/test execution (commands + exit codes + output), not simulation.

## Final pass criteria

Run passes if all stage gates pass and:

1. Six artifacts complete.
2. Closed build loop iteration present.
3. No orphan unknowns outside assumptions ledger.
