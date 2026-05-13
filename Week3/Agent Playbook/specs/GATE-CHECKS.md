# Gate Checks — Gate 3 Quality Gates

## Global quality gates (apply to all stages)

- [ ] All claims are concrete and testable (no vague aspirations)
- [ ] No unresolved TODOs or placeholder text in final output
- [ ] Assumptions tagged with confidence level: [CONFIRMED], [INFERRED], [ASSUMED]
- [ ] Cross-artifact consistency holds (see ARTIFACT-SPEC.md §Cross-artifact)
- [ ] All stage/gate decisions logged in run-meta
- [ ] No stage attempted after a failed gate without gate re-pass

## Per-stage gates

### Stage 0 — PRE_FLIGHT_BOOTSTRAP

- [ ] Target folder created with all template files
- [ ] Run-meta directory exists with initial state/events files
- [ ] All input sources verified accessible (discovery, specs, exercise)
- [ ] Pushback memo status checked (present or flagged for operator)

### Stage 1 — REFINE_PROBLEM_FRAMING

- [ ] "10x without 10x-ing" decoded into quantified architectural requirements
- [ ] Real multiplier (14.3x) stated, not the marketing framing
- [ ] Metrics have baseline, target, measurement method
- [ ] Both prior failures referenced with differentiation
- [ ] Every assumption has confidence tag and validation path
- [ ] Problem frame is "system decides, human reviews exceptions"

### Stage 2 — REFINE_INTAKE_SCOPE

- [ ] Stakeholder map identifies availability blockers
- [ ] Risk register has likelihood + impact + actionable mitigation
- [ ] Out-of-scope rationale is interpreted (not verbatim from scenario)
- [ ] MVP scope has phased delivery with dependencies
- [ ] Constraints are hard constraints (not aspirations)

### Stage 3 — REFINE_ARCHITECTURE

- [ ] At least 2 LLM agents with specific decision examples rules can't handle
- [ ] At least 2 deterministic components with justification for NOT using LLM
- [ ] Minimum 2 ADRs with alternatives + consequences + revisitation conditions
- [ ] Concurrency handling explicit (multi-hospital same-nurse)
- [ ] Autonomy ramp defined (Phase 0 → Phase 1)
- [ ] Pipeline diagram present and accurate
- [ ] Credential check is explicitly deterministic

### Stage 4 — GENERATE_CAPABILITY_SPECS

- [ ] Both specs reference shared glossary
- [ ] D4a output contract matches D4b input contract
- [ ] Each spec has minimum 3 worked edge-case examples
- [ ] Confidence scoring defined with threshold semantics
- [ ] Escalation triggers defined for each agent
- [ ] Non-goals explicitly stated per agent
- [ ] A developer could implement core behavior without clarifying questions
- [ ] Concurrency contract defined for D4b

### Stage 5 — FORMAT_BUILD_LOOP_RESPONSE

- [ ] References Cascade Public Libraries (NOT MedFlex)
- [ ] All 8 signals classified
- [ ] Classification uses exact FDE taxonomy terms
- [ ] Each signal has spec citation
- [ ] Response tone matches classification category
- [ ] Reflection paragraph present (100–150 words)

### Stage 6 — GENERATE_CLIENT_FEEDBACK

- [ ] Every pushback point addressed (no gaps)
- [ ] Each response has: acknowledge → reason → outcome
- [ ] At least one scope-held with firm reasoning
- [ ] No blanket agreement or blanket dismissal
- [ ] Trade-offs named explicitly
- [ ] References specific architectural decisions from D3

### Stage 7 — GENERATE_VALIDATION_PLAN

- [ ] Coverage: accuracy, edge cases, failure modes, compliance
- [ ] Per-capability validation with acceptance thresholds
- [ ] System concerns: rate limits, regulatory drift, model drift, SPOFs
- [ ] Every failure mode has detection + mitigation
- [ ] Testing strategy spans unit → integration → shadow → production
- [ ] Rollback plan defined

### Stage 8 — GENERATE_REFLECTION

- [ ] Honest and specific (names concrete decisions, not abstractions)
- [ ] At least one acknowledged weakness without excuse
- [ ] "What would change" is scoped and actionable
- [ ] References specific deliverables

### Stage 9 — PREPARE_SELF_SPEC_TEMPLATE

- [ ] Template structure matches D9 requirements (sections a–d)
- [ ] Instructions clear for live execution
- [ ] FDE taxonomy reference included for in-exam use

### Stage 10 — CONSISTENCY_REVIEW

- [ ] All 10 cross-artifact consistency rules checked
- [ ] D4a output → D4b input schema alignment verified
- [ ] Metrics in D1 → thresholds in D7 traced
- [ ] Risks in D2 → failure modes in D7 traced
- [ ] D6 references match current D1–D3 content (not stale)
- [ ] Glossary terms used consistently

### Stage 11 — FINAL_QA

- [ ] All 9 deliverables present in target folder
- [ ] No placeholder text or TODOs remaining
- [ ] File naming matches required convention
- [ ] Shared glossary file present
- [ ] Total package is coherent when read end-to-end
- [ ] Verbal defense preparation: identify 2 strongest architectural decisions and 2 acknowledged weaknesses

## Final pass criteria

All stage gates pass AND:
- 9 deliverable files exist (D9 may be template if pre-exam run)
- Shared glossary exists
- Run-meta evidence complete
- Consistency review result is PASS or PASS_WITH_CONDITIONS
- No stage ran out of order after a failure
