# Agent Playbook - Week 2 ATX Deliverables

This folder is a self-contained playbook for producing the full Week 2 ATX artifact set with an orchestrator agent and specialized sub-agents.

## What this playbook produces

1. `01-cognitive-load-map.md`
2. `02-delegation-suitability-matrix.md`
3. `03-volume-value-analysis.md`
4. `04-agent-purpose-document.md`
5. `05-system-data-inventory.md`
6. `06-discovery-questions.md`
7. `CLAUDE.md`

## Folder responsibilities

- `RUNBOOK.md` - how an operator runs a full execution.
- `specs/` - canonical process, input, artifact, and gate definitions.
- `prompts/` - execution instructions for orchestrator and sub-agents.
- `templates/` - output structure only (no policy definitions).
- `scripts/` - automation helpers for bootstrap, validation, and optional scoring.

## Design principle

`specs/` is the single source of truth for definitions. Prompts and templates should reference specs, not re-define them.
