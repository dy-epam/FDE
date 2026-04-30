# Scenario Input Spec

This document defines how the orchestration run receives scenario context.

## Supported input modes

### Mode A - Inline text

Pass the full scenario description as text at run start.

Required fields:

- `scenario_text`
- `target_folder`

Optional:

- `scenario_id` (human label only)
- `scenario_name`

### Mode B - File reference

Pass a path to a file that contains scenario description.

Required fields:

- `scenario_file_path`
- `target_folder`

Optional:

- `scenario_id`
- `scenario_name`

## Normalized runtime contract

Before Stage A (Discovery), orchestrator must normalize inputs to:

- `scenario_source_type`: `INLINE_TEXT` or `FILE_PATH`
- `scenario_text`: resolved plain text
- `scenario_reference`: original input (id or path)
- `target_folder`: output root

If normalization fails:

- stop run
- emit clear error:
  - missing scenario input
  - file not found
  - file unreadable
  - empty scenario text

## Minimal scenario quality checks

Run these checks before discovery:

1. Scenario has an operational context (domain + team/workflow).
2. Scenario has at least one hard constraint or non-negotiable boundary.
3. Scenario has at least one measurable problem signal (volume, latency, quality, cost, risk).

If any check fails, do not proceed automatically. Ask for scenario clarification.
