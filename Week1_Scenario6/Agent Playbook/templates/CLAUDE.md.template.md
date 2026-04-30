# CLAUDE.md

> **Status:** Operating frame for Claude Code in this scenario pack. **`03-agent-spec.md`** is authoritative if this file disagrees.

This file stays short. Default behavior and invariants at a glance; **do not duplicate** long spec sections here — use the links below.

---

## Target pack

- **Scenario ID:** `<SCENARIO_ID>`
- **Scenario name:** `<SCENARIO_NAME>`
- **Target root:** `<TARGET>` (paths below are relative to this folder unless noted)

---

## Purpose and scope

`<PURPOSE_AND_SCOPE_SUMMARY>`

Business situation, metrics, and explicit out-of-scope: **`01-problem-statement.md`**.

---

## Source of truth (read order)

| Topic | File |
|-------|------|
| Problem, metrics, out-of-scope | `01-problem-statement.md` |
| Delegation, escalation, human vs agent boundaries | `02-delegation-analysis.md` |
| Entities, state machines, decision logic, integrations, guardrails | `03-agent-spec.md` |
| Validation scenarios, edge cases, failure modes | `04-validation-design.md` |
| Assumptions, unknowns, ledger | `05-assumptions-and-unknowns.md` |
| Features, iterations, sequencing, DoD | `06-implementation-plan.md` |
| Discovery notes (grounding) | `discovery/discovery-results.md` |

If unsure, **defer to those files** instead of inventing policy.

---

## Current coding session

- **Build-loop folder:** `build-loop/<BUILD_LOOP_FOLDER>/`
- **Immediate build contract (authoritative for this run):** `build-loop/<BUILD_LOOP_FOLDER>/prompt.md`
- **Feature in focus:** `<FEATURE_ID>` — `<FEATURE_NAME>` (must align with `06-implementation-plan.md`)

---

## Invariants (non-duplicative)

- Apply **deterministic** rules and boundaries from `03` and `02`; do not replace them with prose guesses.
- **Never bypass** required human review or escalation paths defined in `02` / `03`.
- If the spec is insufficient or ambiguous, **stop and surface the gap** in `build-loop/<BUILD_LOOP_FOLDER>/diagnosis.md` (and fix via `fix.md` / spec updates) rather than inventing product or compliance policy.

---

## Execution defaults for Claude Code

- Prefer **rule-following and explicit contracts** over informal interpretation.
- If this file lacks detail: read **`03-agent-spec.md`**, then **`04-validation-design.md`**, then **`06-implementation-plan.md`**.
- New cross-cutting unknowns: log in **`05-assumptions-and-unknowns.md`** (do not hide them in code comments only).
- If multiple escalation or boundary patterns conflict: **escalate** in the sense defined by `02`/`03` and document ambiguity.
