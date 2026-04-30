# Agent Playbook - Scenario to 6 Artifacts

This folder is a self-contained playbook for producing all Week-1 style artifacts from a scenario provided at runtime.

Supported scenario input modes:

1. Scenario text pasted directly into orchestrator input.
2. File path to scenario text (the agent reads the file at runtime).

## What this playbook produces

1. `01-problem-statement.md`
2. `02-delegation-analysis.md`
3. `03-agent-spec.md`
4. `04-validation-design.md`
5. `05-assumptions-and-unknowns.md`
6. `06-implementation-plan.md`
7. One closed build-loop iteration (`prompt -> output -> diagnosis -> fix -> rerun evidence`)

## Core files to use

- `RUNBOOK.md` - execution order and operator workflow.
- `specs/PROCESS-SPEC.md` - stage-by-stage process contract.
- `specs/ARTIFACT-SPEC.md` - requirements for each final artifact.
- `specs/SCENARIO-INPUT-SPEC.md` - runtime scenario input contract (text or file path).
- `specs/GATE-CHECKS.md` - pass/fail quality gates (self-contained checklist).
- `prompts/00-orchestrator-master-prompt.md` - controller prompt.
- `prompts/01-09-*.md` - specialized stage prompts.
- `templates/` - starter templates for final docs, customized discovery prompt, build-loop feature prompt, and root `CLAUDE.md` for coding agents.
- `scripts/bootstrap-playbook.ps1` - idempotent pre-flight bootstrap for target folder setup.
- `scripts/validate-bootstrap.ps1` - mandatory pre-flight validation gate.

## Design principle

No external instructions are required to execute the flow. External sources may still be used as scenario content inputs, but process and quality logic lives entirely in this folder.
