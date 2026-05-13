# Scenario Input Spec

This document defines how orchestration receives scenario context.

## Supported input modes

### Mode A - Inline text

Pass scenario description directly in the run input.

Required fields:

- `scenario_text`
- `target_folder`

Optional:

- `scenario_id`
- `scenario_name`

### Mode B - File reference

Pass a path to a scenario file.

Required fields:

- `scenario_file_path`
- `target_folder`

Optional:

- `scenario_id`
- `scenario_name`

## Normalized runtime contract

Before `COGNITIVE_LOAD_MAP`, orchestrator normalizes input to:

- `scenario_source_type`: `INLINE_TEXT` or `FILE_PATH`
- `scenario_text`: resolved text content
- `scenario_reference`: source id/path for traceability
- `target_folder`: output root

If normalization fails, stop and return a concrete error:

- missing scenario input
- file not found or unreadable
- empty scenario text

## Scenario source for this project

Scenario text lives in `from Teams/Week2/enriched_scenarios.md`. Extract the `## Scenario 6 (enriched)` section and pass it as `SCENARIO_TEXT`. Do not pass the full file — it covers all 7 scenarios.

- `scenario_id`: `6`
- `scenario_name`: `JASI Academic Journal Desk-Review Triage`

## Minimal scenario quality checks

Orchestrator must verify:

1. At least 4 work streams are identifiable.
2. At least one hard operational/system constraint exists.
3. At least one measurable pain signal exists (volume, latency, error rate, cost, or risk).
4. The scenario contains enough material to derive stakeholder-facing discovery questions.

If any check fails, do not continue automatically. Request clarification before stage execution.
