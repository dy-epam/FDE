# Artifact Spec - Week 2

This file defines the minimum requirements for each final artifact.

## `01-cognitive-load-map.md`

Must include:

1. Exactly 4 work streams named from scenario context.
2. Full decomposition for at least 2 work streams:
   - jobs to be done
   - micro-tasks
   - cognitive dimensions
3. Cognitive zones and breakpoints with rationale.
4. Evidence tags for claims (`[SCENARIO]`, `[INFERRED]`, `[ASSUMED]`).
5. Explicit lived-work vs documented-work mismatches.

## `02-delegation-suitability-matrix.md`

Must include:

1. Task clusters mapped from the cognitive load map.
2. Dimension scoring per cluster (at minimum):
   - rule clarity
   - exception volatility
   - risk/compliance sensitivity
   - data/system readiness
   - reversibility
3. Delegation archetype per cluster with rationale:
   - `FULLY_AGENTIC`
   - `AGENT_LED_WITH_OVERSIGHT`
   - `HUMAN_LED_WITH_AGENT_SUPPORT`
   - `HUMAN_ONLY`
4. Anti-pattern check: explicit statement why not everything is fully agentic.
5. Escalation boundaries for low-confidence or high-risk cases.

## `03-volume-value-analysis.md`

Must include:

1. 4-stream comparison table with volume and value signals.
2. Scoring logic and weighting assumptions.
3. Quadrant/priority narrative identifying primary target stream.
4. Why selected stream wins versus second-best option.
5. Risks of wrong target choice and mitigation.

## `04-agent-purpose-document.md`

Must include:

1. Purpose and scope boundary for the selected stream.
2. Activity catalog and non-goals.
3. KPI set with baseline, target, and measurement method.
4. Autonomy matrix by activity.
5. Escalation triggers and owners.
6. Failure modes and fallback behaviors.
7. Buildable boundary statement (what can be built now vs blocked by missing data).

## `05-system-data-inventory.md`

Must include:

1. Required systems and data assets.
2. Access state per dependency:
   - available now
   - available with integration work
   - missing
3. Risk classification (security, compliance, reliability, latency).
4. Legacy billing batch-export constraints explicitly addressed.
5. Mitigation plan for each critical gap.

## `06-discovery-questions.md`

Must include:

1. Prioritized questions for Main Stakeholder.
2. Each question must include:
   - why it matters
   - which design decision changes based on answer
   - expected answer ranges
3. Questions must be concrete and design-sensitive (no generic discovery prompts).
4. Coverage across operations, delegation boundaries, and system constraints.

## `CLAUDE.md`

Must include:

1. Repository workflow conventions for coding agent execution.
2. Links to all six analysis artifacts.
3. Build-loop guardrails:
   - test before commit
   - no hallucinated integrations
   - explicit unknown handling
4. Escalation behavior for ambiguity and missing dependencies.

## Cross-artifact consistency requirements

1. Delegation archetypes in `02` match autonomy matrix in `04`.
2. Primary target in `03` is the target stream in `04`.
3. System constraints in `05` appear in failure modes/escalations in `04`.
4. Discovery questions in `06` reference unresolved assumptions from `01-05`.
5. `CLAUDE.md` references real artifact paths that exist.
