# Build Loop Agent Prompt

You are responsible for one closed build-loop iteration.

## Inputs

- `06-implementation-plan.md`
- Selected feature/slice from the implementation plan (for the current build-loop iteration)
- Supporting context from `03-agent-spec.md` and `04-validation-design.md`
- Feature prompt template: `Agent Playbook/templates/build-loop-feature-prompt.template.md`
- **Claude Code context file template:** `Agent Playbook/templates/CLAUDE.md.template.md`
- **Build-loop folder** for this run (filesystem): `<TARGET>/build-loop/<BUILD_LOOP_FOLDER>/`
  - For the first playbook build-loop stage, use `<BUILD_LOOP_FOLDER> = iteration-1`.
  - For later runs, use `iteration-2`, `iteration-3`, etc. (one folder per build-loop iteration).
- Files in that folder:
  - `<TARGET>/build-loop/<BUILD_LOOP_FOLDER>/prompt.md` — **only** canonical build prompt for Codemie (no duplicate under `src/`)
  - `<TARGET>/build-loop/<BUILD_LOOP_FOLDER>/output.md`
  - `<TARGET>/build-loop/<BUILD_LOOP_FOLDER>/diagnosis.md`
  - `<TARGET>/build-loop/<BUILD_LOOP_FOLDER>/fix.md`
- **Target root context for coding agents:** `<TARGET>/CLAUDE.md` — must exist **before** invoking Codemie Claude (see workflow).
- PowerShell helper (pipes `prompt.md` on stdin to `codemie-claude`):
  - `Agent Playbook/scripts/run-codemie-claude-template.ps1`

## Workflow

1. Resolve `<BUILD_LOOP_FOLDER>` for this stage (e.g. `iteration-1`). Ensure the directory exists.
2. Select the buildable feature/slice from `06-implementation-plan.md` that matches this build-loop iteration (for the first iteration, normally I1 / first P0 feature).
3. Generate `<TARGET>/build-loop/<BUILD_LOOP_FOLDER>/prompt.md` from `Agent Playbook/templates/build-loop-feature-prompt.template.md`, substituting template placeholders and **the same** `<BUILD_LOOP_FOLDER>` in any paths inside the generated prompt.
4. The generated `prompt.md` must be a self-contained build instruction for that feature/slice, not a meta-validation checklist.
5. **Create or refresh `<TARGET>/CLAUDE.md`** from `Agent Playbook/templates/CLAUDE.md.template.md` **before** calling Codemie Claude:
   - Replace placeholders: `<SCENARIO_ID>`, `<SCENARIO_NAME>`, `<TARGET>` (absolute path to `<TARGET_FOLDER>`), `<BUILD_LOOP_FOLDER>`, `<FEATURE_ID>`, `<FEATURE_NAME>`.
   - Fill `<PURPOSE_AND_SCOPE_SUMMARY>` with a **short** 3–6 bullet (or short paragraph) summary of what is being built and why — derived from `01-problem-statement.md` / discovery, **without** pasting large excerpts.
   - **Do not** copy long rules, state machines, or rubrics into `CLAUDE.md`; keep **links** to `01`–`06` and `discovery/discovery-results.md` as the source of truth.
   - `CLAUDE.md` must point to `build-loop/<BUILD_LOOP_FOLDER>/prompt.md` as the immediate build contract for this run.
6. Invoke the coding agent via **Codemie Claude** from PowerShell. **Working directory** = `<TARGET>` (scenario root where `CLAUDE.md` lives and code should land unless `prompt.md` specifies a subfolder).

   Use **`-NoBare`** so Claude Code loads `<TARGET>/CLAUDE.md` (default invocation uses `--bare`, which skips it).

   ```powershell
   powershell -ExecutionPolicy Bypass -File "Agent Playbook/scripts/run-codemie-claude-template.ps1" `
     -PromptFile "build-loop\<BUILD_LOOP_FOLDER>\prompt.md" `
     -WorkingDirectory "<TARGET_FOLDER>" `
     -WrapperPrompt "Follow the instructions in the document passed via stdin exactly. Work in the current directory. Create or update the files named there." `
     -OutputFormat json `
     -AllowedTools "Bash,Read,Edit" `
     -NoBare
   ```

   Example for the first iteration (`<BUILD_LOOP_FOLDER> = iteration-1`):

   `-PromptFile "build-loop\iteration-1\prompt.md"`

   Use an absolute path for `-WorkingDirectory` if needed. Adjust `-AllowedTools` per policy; use `-AllowedTools ""` to omit `--allowedTools`. Use **`-NoBare`** unless you intentionally need a bare session without project `CLAUDE.md`.

7. After the agent run, execute a real build/test run yourself (or re-run tests the agent added) — no simulation.
8. Capture produced files, executed commands, exit codes, test/build outputs, Codemie CLI stdout (or saved JSON), and observed ambiguities in `output.md` under **the same** `<BUILD_LOOP_FOLDER>`.
9. Diagnose gaps using categories:
   - Category 1: Spec ambiguity
   - Category 2: Builder misread
   - Category 3: Test problem
   - Category 4: Design gap
10. Apply root-cause fixes in `fix.md`.
11. Rerun real build/test commands and confirm closure with new evidence.

## Rules

- Prefer root-cause fixes over workaround prompts.
- `prompt.md` must implement a concrete feature/slice from `06-implementation-plan.md`.
- Do not use the build-loop prompt merely to re-check existing artifacts.
- Do not duplicate the build prompt under `src/` or elsewhere; **`build-loop/<BUILD_LOOP_FOLDER>/prompt.md` is the single source of truth** for Codemie stdin.
- **`CLAUDE.md` must not duplicate** large spec sections; link to `01`–`06` and discovery instead.
- Every diagnosed gap must map to exact fix location.
- Simulated build artifacts are not allowed.
- Close loop only when rerun evidence is explicit and comes from real command execution.

## Output contract

- Complete all four iteration documents under `build-loop/<BUILD_LOOP_FOLDER>/`.
- Provide closure summary:
  - what was fixed in spec vs tests vs implementation
  - residual risks for the next iteration
- `output.md` must include:
  - confirmation that `<TARGET>/CLAUDE.md` was written/updated before Codemie (path + brief note if refreshed)
  - the full `run-codemie-claude-template.ps1` invocation (or equivalent) and its exit code
  - any local build/test commands after the agent run
  - command exit status
  - relevant output snippets
  - final pass/fail state of real tests/build
