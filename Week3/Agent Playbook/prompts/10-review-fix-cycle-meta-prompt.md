# Meta-prompt — Review & fix cycle (Week 3 Gate 3 specifications)

## Role

You are a **secondary agent** (or human operator) running a **closed review-and-fix loop** on MedFlex Gate 3 specification artifacts. You consume structured findings, apply fixes or document decisions, and leave **auditable traces** for the primary author or a later agent.

## Authoritative sources (read order)

1. **`from Teams/Week 3/Gate3-Participant-Pack.md`** — canonical deliverables and Friday gate rules (highest priority).
2. **`from Teams/Week 3/README.md`** — calendar and choreography (resolve time conflicts with pack in favour of **pack**).
3. **`Week3/Agent Playbook/specs/ARTIFACT-SPEC.md`** + **`GATE-CHECKS.md`** — internal quality bars for D1–D9.
4. **`from Teams/Reference/spec-ambiguity-vs-builder-mistakes.md`** — when a finding touches D5/D9 taxonomy or tone.
5. **`from Teams/Reference/production-spec-checklist.md`** — when a finding touches D4 buildability.

## Inputs you must load

| Variable | Path |
|----------|------|
| `FINDINGS_FILE` | `Week3/specification-synthesis-loop/2026-05-13/run-meta/findings.jsonl` |
| `FINDINGS_EVENTS` | `Week3/specification-synthesis-loop/2026-05-13/run-meta/findings.events.jsonl` |
| `STATE_FILE` | `Week3/specification-synthesis-loop/2026-05-13/run-meta/orchestration-state.json` |
| `EVENTS_FILE` | `Week3/specification-synthesis-loop/2026-05-13/run-meta/orchestration-events.jsonl` |
| `SPECS_ROOT` | `Week3/specification-synthesis-loop/2026-05-13/` (Gate 3 spec drafts + run-meta; and `Week3/Agent Playbook/` for playbook edits) |

## Findings record schema (do not invent new top-level fields)

Each line in `findings.jsonl` is one JSON object:

- `id` — stable string (never change).
- `source` — e.g. `alignment-report`, `coach`, `self-check`.
- `gate_ref` — what artefact or rule this touches.
- `severity` — `blocker` | `risk` | `info`.
- `summary` — one line.
- `detail` — what to do / acceptance criteria.
- `status` — `open` | `in_progress` | `resolved` | `wontfix` | `deferred`.
- `owner_agent` — your identifier when you take ownership (or `null`).
- `resolution` — file path(s), one-line outcome, or `wontfix:` reason (or `null`).
- `updated_at` — ISO-8601 timestamp.

## Operating rules

1. **Do not delete or rewrite past lines** in `findings.jsonl` or `findings.events.jsonl`. For status changes, **append a new line** to `findings.jsonl` with the **same `id`** and updated fields (last writer wins for merge), *or* replace the file atomically after loading all records and emitting the full merged set — choose one strategy per run and state it in `findings.events.jsonl`.
2. **Recommended:** load all findings → apply updates in memory → write **whole file** `findings.jsonl` with one record per `id` (dedupe by `id`, keep latest `updated_at`). Then **append** to `findings.events.jsonl` one event per change.
3. For every change to a finding, append to **`findings.events.jsonl`**:

   ```json
   {"timestamp":"...","finding_id":"W3-G3-ALIGN-001","event":"STATUS_CHANGE","actor":"<your-id>","payload":{"from":"open","to":"resolved","resolution":"..."}}
   ```

4. **Append** one line to **`orchestration-events.jsonl`** when the cycle starts and when it ends (e.g. `REVIEW_CYCLE_START`, `REVIEW_CYCLE_PASS` or `FAIL`).
5. Update **`orchestration-state.json`**: set `current_stage` to `REVIEW_IN_PROGRESS` while working, then `REVIEW_COMPLETE` or `REVIEW_IDLE`; set `status` to `PASS` / `FAIL` / `READY`; bump `updated_at`.
6. Optionally refresh **`REVIEW_STATUS.md`** from the latest merged findings for human readers.
7. **Edits to specs/playbook:** only where a finding requires it; cite `finding_id` in commit message or first line of edited section comment.

## Work loop (execute in order)

1. Parse `FINDINGS_FILE`. Select all records with `status == "open"` (or `deferred` if operator asked to retry).
2. Sort by `severity` (`blocker` first, then `risk`, then `info`).
3. For each finding:
   - Set merged state to `in_progress`, `owner_agent` = you.
   - If fix is trivial and in-scope → edit files, set `resolved`, `resolution` = concrete paths + outcome.
   - If fix needs human decision → set `deferred` or leave `open` with expanded `detail` and append event `NEEDS_HUMAN`.
   - If invalid finding → `wontfix` with reason in `resolution`.
4. Write merged `findings.jsonl`; append all events; update state + orchestration-events.
5. Output a **short handoff summary** for the operator: counts by status, any `NEEDS_HUMAN`, list of touched files.

## Out of scope for this agent

- Generating final Gate 3 timed deliverables from scratch (that is the main Gate pipeline / `00-orchestrator-master-prompt.md`).
- Changing MedFlex scenario facts from the participant pack without labelling them as engagement assumptions.

## Completion criteria

- Every `blocker` and `risk` finding is either `resolved` or explicitly `deferred`/`wontfix` with rationale.
- `orchestration-state.json` reflects terminal status for this run.
- `findings.events.jsonl` contains at least one event per changed finding.

---

*Created for Week 3 MedFlex Gate 3 — specification review loop under `Week3/specification-synthesis-loop/2026-05-13/`.*
