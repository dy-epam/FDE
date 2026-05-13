# ATX Reverse-Engineered Method Guide

## Why this guide exists

This guide reconstructs the method implicit in the source deliverables and turns it into a reusable operating playbook.

It explains how to move from a client situation to an AI-agent build plan while preserving governance, risk controls, and human decision authority where needed.

---

## End-to-end flow (the method in one view)

1. **Start from the client situation (scenario)**  
   Define operating reality, constraints, stakeholders, outcomes at risk, and existing system landscape.

2. **Run structured discovery**  
   Elicit lived workflow (not just documented workflow), pause points, exceptions, judgment calls, and escalation breakpoints.

3. **Map cognitive load by stream and task**  
   Decompose work into streams -> jobs-to-be-done -> micro-tasks; identify codifiable versus judgment-heavy zones.

4. **Assess delegation suitability**  
   Rate tasks against structure, determinism, exceptions, risk, tool coverage, and turn-taking needs; assign delegation archetypes.

5. **Score and prioritize with ATX gates + Volume x Value**  
   Apply the suitability gate to each stream first (feasibility/safety), then score each gate-passing stream with `Execution Frequency x Non-Deterministic Decision Effort`, then run feasibility and economics checks for each prioritized stream before wave selection.

6. **Define the agent purpose and autonomy contract**  
   Specify agent job-to-be-done, in/out of scope, mandatory HITL boundaries, escalation triggers, and KPIs.

7. **Convert into phased implementation plan**  
   Sequence build by dependency closure, risk gating, and measurable pilot criteria; expand autonomy only with evidence.

---

## Stage 0 - Client situation framing

### Objective
Create a decision-quality problem frame before any solution design.

### Required outputs
- Operating context snapshot (volume, team roles, systems, policy reality).
- Strategic objective (for example: protect critical reviewer capacity while improving triage speed).
- Hard constraints and risk posture (reputation/compliance/fairness boundaries).

### Artifact and attributes
**Artifact:** `Scenario Context Brief`  
**Core attributes:**
- `domain` (industry/journal/function)
- `primary_stakeholder` and `decision_owners`
- `business_priority` and `failure_modes`
- `work_streams`
- `tool_landscape`
- `known_constraints`
- `known_unknowns_initial`

---

## Stage 1 - Discovery

### Objective
Capture how work actually happens and where automation boundaries must be drawn.

### Method
- Use targeted elicitation questions, not generic interviews.
- Force concrete case walkthroughs.
- Capture "documented vs lived" divergences as first-class design signals.
- Record assumptions explicitly when evidence is missing.

### Artifacts and attributes
**Artifact 1:** `Discovery Session Prompt` (how to ask)  
**Core attributes:**
- `role_simulation_boundary` (anti-invention guardrail)
- `question_clusters` (pain/volume, cognitive load, delegation, economics, systems)
- `evidence_capture_fields` (pause points, exceptions, tools, latency, risk)

**Artifact 2:** `Discovery Session Result` (what was learned)  
**Core attributes:**
- `confirmed_facts`
- `lived_vs_documented_deltas`
- `breakpoints`
- `delegation_signals_by_dimension`
- `assumptions_log`
- `unknowns_and_required_evidence`

### Quality checks
- Facts separated from assumptions.
- Every major claim is evidence-backed or labeled uncertain.
- Contradictions are preserved, not normalized away.

---

## Stage 2 - ATX assessment (Cognitive Load Map)

### Objective
Turn discovery into analyzable work structure.

### Decomposition model
`Stream -> Job to be Done -> Micro-task -> Decision point -> Escalation condition`

### Artifact and attributes
**Artifact:** `Cognitive Load Map`  
**Core attributes per stream:**
- `trigger`
- `definition_of_done`
- `inputs`
- `cognitive_operations`
- `pause_points_judgment_calls`
- `tools_touched`
- `lived_vs_documented_divergence`
- `escalation_breakpoint`
- `codifiability_signal`

**Micro-task attributes (8-dimension ATX lens):**
- `cognitive_load` (H/M/L)
- `input_structure`
- `decision_determinism`
- `exception_frequency`
- `turn_taking_degree`
- `latency_constraint`
- `compliance_risk_sensitivity`
- `tool_api_availability`

### Why this stage matters
It defines where the agent can execute deterministically versus where it must support humans with evidence and draft rationale.

---

## Stage 3 - Delegation suitability matrix

### Objective
Assign safe delegation mode per task cluster.

### Decision logic
For each cluster, score:
- Input structure
- Determinism
- Exception pressure
- Risk if wrong
- Required gate

Then map to delegation fit:
- `High`: agent-led + oversight
- `Medium`: human-led + agent support
- `Low`: human-only authority

### Artifact and attributes
**Artifact:** `Delegation Suitability Matrix`  
**Core attributes per task cluster:**
- `task_cluster`
- `input_structure`
- `determinism`
- `exception_pressure`
- `risk_if_wrong`
- `delegation_fit`
- `required_human_gate`

**Cross-cutting policy attributes:**
- `escalation_gates` (scope/method/novelty/similarity/rationale/policy)
- `archetype_mapping`
- `exception_rule` (20% threshold for demotion to evidence-only mode)

---

## Stage 4 - Scoring and prioritization

### Objective
Decide what to build first, not only what is valuable.

### 4.1 Suitability gate (must pass before value ranking)
Minimum requirements for each desk-review stream being considered:
- At least `Medium` on `Input Structure`
- At least `Medium` on `Decision Determinism`
- At least `Medium` on `Tool Coverage`
- No unmitigated compliance hard block

Output per stream: `Pass / Conditional Pass / Fail`.

### 4.2 Volume x Value scoring
For each stream:
- `Execution Frequency` (1-5)
- `Non-Deterministic Decision Effort` (1-5)
- `Agentic Value Score = Frequency x Effort`

Interpretation bands for `Agentic Value Score`:
- Lower band: consider the stream only if feasibility is strong and TCO is acceptable.
- Middle band: keep the stream as a candidate and validate with pilot evidence.
- Upper band: treat as high-value priority, still constrained by suitability and risk gates.

### 4.3 Feasibility + economics check
Evaluate:
- Data availability
- Integration feasibility
- Compliance risk
- Context stability
- Organizational readiness
- TCO viability

Then run an explicit economics model for each shortlisted stream:
- baseline human effort cost per case
- expected agent operating cost per case
- expected time-saved profile by case type (non-borderline vs borderline)
- payback and ROI sensitivity by deployment scale

### Artifact and attributes
**Artifact:** `Volume x Value Analysis`  
**Core attributes:**
- `suitability_gate_scores`
- `volume_value_scores`
- `quadrant_position`
- `feasibility_scorecard`
- `economics_assumptions`
- `wave_recommendation`

---

## Stage 5 - Agent purpose definition

### Objective
Convert analysis into a buildable operational contract for the agent.

### Artifact and attributes
**Artifact:** `Agent Purpose Document`  
**Core attributes:**
- `agent_name`
- `job_to_be_done`
- `business_context`
- `delegation_archetype`
- `purpose_statement`
- `in_scope_capabilities`
- `out_of_scope_capabilities`
- `primary_users`
- `hitl_boundaries_mandatory`
- `escalation_triggers`
- `failure_boundaries_safeguards`
- `kpis` (targets + breach thresholds + measurement method)
- `agent_activity_catalog` (task/type/delegation/data/tool/risk)
- `autonomy_matrix` (decides alone / proposes / human takes over)
- `system_data_inventory`
- `context_engineering_design` (memory + retrieval strategy)
- `phase_expansion_logic`

### Buildability rule
If policy or data unknowns are unresolved, the agent stays in assistive mode for the affected stream and does not expand to autonomous decisioning.

---

## Stage 6 - Assumptions and unknowns control layer

### Objective
Prevent unsafe progress based on hidden uncertainty.

### Artifact and attributes
**Artifact:** `Assumptions and Unknowns Log`  
**Core attributes:**
- `id`
- `statement`
- `confidence`
- `impact_if_wrong`
- `validation_path`
- `owner`
- `blocking_level` (for unknowns)
- `interim_operating_default`

### Operating rule
Unknowns that affect governance, API/data availability, or risk policy are implementation phase blockers, not backlog items.

---

## Stage 7 - Implementation plan (build sequence)

### Objective
Turn purpose + constraints into executable phased delivery.

### Phase pattern
1. Preconditions and policy closure
2. Data model and instrumentation
3. Stream modules (sequenced by feasibility/risk)
4. HITL workflow integration
5. Pilot and calibration

### Artifact and attributes
**Artifact:** `Implementation Plan`  
**Core attributes:**
- `objective`
- `build_principles`
- `workstreams`
- `phases`
- `phase_tasks`
- `phase_exit_criteria`
- `dependency_map`
- `pilot_metrics`
- `next_sprint_actions`

### Expansion rule
Autonomy can increase for a given stream only when:
- exception rates are measured and acceptable
- policy dependencies are closed
- override patterns are stable/explainable
- risk owner signs off

---

## Master artifact set (minimum package)

These are the minimum artifacts required to go from scenario to buildable agent plan:

1. `Scenario Context Brief`
2. `Discovery Session Prompt`
3. `Discovery Session Result`
4. `Cognitive Load Map`
5. `Delegation Suitability Matrix`
6. `Volume x Value Analysis`
7. `Agent Purpose Document`
8. `Assumptions and Unknowns Log`
9. `Implementation Plan`
10. `Operating Constraints File` (equivalent role of `CLAUDE.md`)

---

## Artifact dependency graph (practical order)

`Scenario -> Discovery Prompt -> Discovery Result -> Cognitive Load Map -> Delegation Matrix -> VxV Analysis -> Agent Purpose -> Assumptions/Unknowns -> Implementation Plan -> Pilot`

Notes:
- `Assumptions/Unknowns` is both downstream (captured from discovery) and upstream (gates implementation).
- `Operating Constraints` applies across all stages and should be updated whenever risk or policy changes.

---

## Template field checklist (for reuse in new client scenarios)

Use this checklist as a reusable schema for future ATX engagements:

- **Context fields:** domain, stakeholders, baseline volume, strategic priority, risk statement.
- **Discovery fields:** confirmed facts, contradictions, exceptions, breakpoints, unknowns.
- **Task fields:** trigger, done definition, inputs, operations, pause points, escalation points.
- **Delegation fields:** determinism, risk, exceptions, fit level, gate required.
- **Scoring fields:** suitability dimensions, VxV score inputs, feasibility factors, economics assumptions.
- **Purpose fields:** JTBD, scope boundaries, HITL contract, autonomy matrix, KPIs.
- **Delivery fields:** phase plan, dependencies, exit criteria, pilot metrics, expansion criteria.

---

## Practical interpretation for the current package

- The method supports an **agent-support assistant**, not autonomous editorial decisioning in v1.
- In many contexts, highest reasoning value appears in judgment-heavy streams, while highest early feasibility sits in more structured and tool-supported streams.
- Correct sequencing is to build codifiable, high-volume modules first, while preserving strict human gates for borderline and policy-sensitive decisions.

This is the central ATX design principle reflected by the deliverables:  
**optimize cognitive burden safely before optimizing autonomy.**
