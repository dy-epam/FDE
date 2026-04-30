# Build Loop <BUILD_LOOP_FOLDER> - <ITERATION_ID> - <FEATURE_ID> <FEATURE_NAME>

> Context for coding agent: this is a self-contained build prompt for the selected feature/slice from `06-implementation-plan.md`. Build the feature end-to-end with tests. If the prompt is insufficient, surface the exact ambiguity in `diagnosis.md`; do not silently invent product policy.

> Filesystem folder for this build-loop run: `build-loop/<BUILD_LOOP_FOLDER>/` (e.g. `iteration-1`, `iteration-2`). Update only the `output.md`, `diagnosis.md`, and `fix.md` in **that** folder.

## 1. Feature To Build

- Build-loop folder: `<BUILD_LOOP_FOLDER>` (e.g. `iteration-1`, `iteration-2`)
- Feature ID: `<FEATURE_ID>`
- Feature name: `<FEATURE_NAME>`
- Plan iteration label: `<ITERATION_ID>` (e.g. I1 from `06-implementation-plan.md`)
- Source plan: `06-implementation-plan.md`
- Supporting specs: `03-agent-spec.md`, `04-validation-design.md`

## 2. Scope

`<FEATURE_SCOPE>`

## 3. Required Behavior

`<REQUIRED_BEHAVIOR>`

## 4. Inputs And Outputs

### Inputs

`<INPUTS>`

### Outputs

`<OUTPUTS>`

## 5. Acceptance Tests

Implement tests covering:

1. Happy path for `<FEATURE_ID>`.
2. At least one edge case mapped from `04-validation-design.md`.
3. At least one failure or fallback behavior mapped from `04-validation-design.md`.
4. Deterministic behavior for repeated identical inputs.

## 6. Non-Requirements

`<NON_REQUIREMENTS>`

## 7. Deliverables

- Implementation files for `<FEATURE_ID>`.
- Automated tests.
- Minimal README or usage note if needed.
- Update `build-loop/<BUILD_LOOP_FOLDER>/output.md` with:
  - files produced or changed;
  - exact commands run;
  - exit codes;
  - relevant output snippets;
  - final pass/fail state.

## 8. Ambiguity Handling

Record any ambiguity in `build-loop/<BUILD_LOOP_FOLDER>/diagnosis.md` and propose root-cause fixes in `build-loop/<BUILD_LOOP_FOLDER>/fix.md`.
