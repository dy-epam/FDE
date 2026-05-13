# Specification synthesis / review loop — Week 3 (Gate 3)

This folder mirrors the **run-meta** pattern from `Week2_gate/specification-synthesis-loop/2026-05-06/` for **MedFlex Gate 3** work. Canonical path: `Week3/specification-synthesis-loop/2026-05-13/`.

## Layout

| Path | Purpose |
|------|---------|
| `run-meta/orchestration-state.json` | Current review-cycle stage and paths |
| `run-meta/orchestration-events.jsonl` | High-level pipeline events (bootstrap, cycle complete) |
| `run-meta/findings.jsonl` | **Machine-readable queue** — one JSON object per line; agents update `status`, `owner_agent`, `resolution` |
| `run-meta/findings.events.jsonl` | **Append-only audit** — who changed what on which `finding_id` |
| `run-meta/REVIEW_STATUS.md` | Optional human snapshot (refresh from findings) |

## How to run the review cycle

Use the meta-prompt in the Agent Playbook:

`Week3/Agent Playbook/prompts/10-review-fix-cycle-meta-prompt.md`

## Authoritative Gate 3 requirements

`from Teams/Week 3/Gate3-Participant-Pack.md` (and `README.md` in that folder) override playbook defaults when they conflict.
