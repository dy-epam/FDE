# Artifact Spec

This file defines what each final artifact must contain.

## `01-problem-statement.md`

Must include:

1. Business situation grounded in scenario data.
2. User/stakeholder perspective (today vs target).
3. Business perspective and risk posture.
4. Success metrics with:
   - definition
   - baseline
   - target
   - measurement method
   - linked assumptions
5. Metric hierarchy (conflict tie-break order).
6. Explicit out-of-scope.

## `02-delegation-analysis.md`

Must include:

1. Delegation model statement.
2. End-to-end process map with per-step labels:
   - `[Agent Alone]`
   - `[Agent + Log]`
   - `[Agent + Review]`
   - `[Human]`
3. Boundary rationale by step.
4. Escalation triggers + owners.
5. At least one explicit boundary stress test.
6. SLA accounting.

## `03-agent-spec.md`

Must include:

1. Purpose and scope.
2. Entity model with constraints and relationships.
3. State machine with valid transitions.
4. Deterministic decision/rubric logic.
5. Process flow.
6. Integration contracts:
   - auth
   - request and response shape
   - timeout
   - retry
   - fallback
7. Cost and circuit-breaker rules.
8. Governance and audit requirements.
9. "Must NOT do" constraints.

## `04-validation-design.md`

Must include:

1. At least one happy path end-to-end test.
2. At least five edge cases (null, boundary, state, timing, concurrency).
3. At least three failure modes with recovery behavior.
4. At least one delegation-boundary validation scenario.
5. Cross-capability and race-condition checks.
6. Evaluation protocol with explicit acceptance criteria.

## `05-assumptions-and-unknowns.md`

Must include:

1. Assumption ledger (`A1...An`) with status:
   - `[Known]`
   - `[Assumed]`
   - `[Flagged for Validation]`
2. For each assumption:
   - why it matters
   - what breaks if wrong
   - next validation step
   - owner
   - applicability (`TEST_BUILD`, `PRODUCTION`, `BOTH`)
3. Prioritized validation queue.
4. Cross-reference index back to other artifacts.

## `06-implementation-plan.md`

Must include:

1. Feature inventory derived from `03-agent-spec.md`.
2. Prioritization and sequencing rationale (why this order).
3. Dependency map between features.
4. Iteration breakdown (I1, I2, I3...) with scope per iteration.
5. Per-feature Definition of Done.
6. Mapping from features to validation scenarios in `04-validation-design.md`.
7. Entry/exit gates per iteration.
8. Risk and assumption links (`A*`) for each iteration.

## Cross-artifact consistency requirements

1. Metrics in `01` are testable via scenarios in `04`.
2. Delegation boundaries in `02` match process and permissions in `03`.
3. Every unresolved item in `01-04` appears in `05`.
4. `06` sequencing is consistent with dependencies and constraints in `03`.
5. Build-loop findings update the relevant artifact and/or assumptions ledger.
