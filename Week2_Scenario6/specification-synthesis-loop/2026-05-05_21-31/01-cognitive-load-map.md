# 01 — Cognitive Load Map
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Source material: enriched_scenarios.md (Scenario 6), discovery-session-result.md
> Author: ATX Stage 1 synthesis

---

## 1. Scenario Framing

- **Scenario ID/name:** 6 — JASI Academic Journal Desk-Review Triage
- **Journal:** JASI (Journal of Applied Statistics in Industry), UK, quarterly, Edinburgh society publisher
- **Submission volume:** ~1,400 manuscripts/year; ~25% acceptance rate
- **Editorial team:** Prof. Eleanor Whittaker (EiC, 20% time); 3 AEs (10–15% each); 1 Editorial Assistant (0.4 FTE)
- **Scope note:** This map covers desk-review only (pre-peer-review triage). Post-acceptance, production, and peer-review workflows are out of scope.

---

## 2. Work Streams (exactly 4)

| ID | Stream name | Annual volume | Avg time/case | Annual burden (hrs) |
|----|-------------|--------------|---------------|---------------------|
| S1 | Scope/Fit Screening | ~1,400 | ~10 min | ~233 hrs |
| S2 | Methodology Adequacy Check | ~1,400 | ~25 min | ~583 hrs |
| S3 | Novelty Assessment | ~1,400 | ~20 min | ~467 hrs |
| S4 | Plagiarism + Writing Quality Screen | ~1,400 | ~10 min | ~233 hrs |

**Throughput context [SCENARIO]:** ~770 (55%) desk-rejected; ~630 (45%) proceed to peer review. All four streams run on each submission. Total annual desk-review burden: ~1,516 hrs across the editorial team.

---

## 3. Deep Decomposition — S1: Scope/Fit Screening

### 3.1 Jobs to Be Done (S1)

1. **Determine whether the manuscript's subject domain falls within JASI's stated editorial scope** — applied statistics in an industrial context, with meaningful quantitative methodology.
2. **Apply fit heuristics to boundary cases** — e.g., submissions that are predominantly case studies, purely computational, or primarily from adjacent fields (econometrics, biostatistics, quality engineering).
3. **Route in-scope submissions forward** to S2/S3/S4 processing or flag for AE assignment.
4. **Generate desk-reject rationale** for clearly out-of-scope manuscripts with scope-violation reference.
5. **Manage the 10% of cases where scope is genuinely ambiguous** — requires EiC or AE consultation before routing.

### 3.2 S1 Micro-Tasks Table

| Step | Micro-task | Cognitive dimension | Zone | Breakpoint risk | Evidence tag |
|------|------------|---------------------|------|-----------------|--------------|
| S1-1 | Read abstract and keywords for domain classification | Pattern recognition; vocabulary matching | Routine | Low — clear field markers in most cases | [SCENARIO] |
| S1-2 | Check stated methodology against JASI scope criteria | Rule application; schema matching | Routine | Low — methodology type usually explicit | [INFERRED] |
| S1-3 | Assess industrial application claim — is it substantive or nominal? | Contextual judgment; domain familiarity | Gray zone | Medium — "industrial" can be claimed loosely | [SCENARIO] |
| S1-4 | Cross-reference keywords with JASI topic taxonomy | Lookup; normalization | Routine | Low — deterministic if taxonomy exists | [ASSUMED] |
| S1-5 | Classify: clear-in / clear-out / borderline | Categorical judgment | Routine | Low for clear cases; High for borderline | [INFERRED] |
| S1-6 | For borderline: draft AE consultation note with evidence | Synthesis; communication | Judgment | High — framing affects AE decision | [INFERRED] |
| S1-7 | For clear-out: select and populate desk-reject template | Template selection; brief rationale | Routine | Low | [ASSUMED] |
| S1-8 | Log decision to ScholarOne workflow state | Data entry; system operation | Routine | Low | [ASSUMED] |

**Zone key:** Routine = low cognitive variability, rule-governed; Gray zone = case-by-case interpretation; Judgment = expert opinion required.

### 3.3 S1 Lived vs. Documented Mismatch

- **Documented policy [INFERRED]:** Scope defined by JASI's published aims-and-scope document. Submissions clearly outside the field are desk-rejected at intake.
- **Lived reality [SCENARIO/INFERRED]:** Borderline scope cases (especially statistical methods applied to non-standard industries, or interdisciplinary statistics work) are not cleanly resolved by the aims-and-scope text. AEs are informally consulted via Slack before formal routing, creating undocumented decision steps.
- **Gap 1:** No formal coded taxonomy of "in-scope" vs. "out-of-scope" sub-domains is confirmed to exist; AEs apply personal heuristics. [ASSUMED]
- **Gap 2:** The 10% borderline rate means roughly 140 cases/year receive informal pre-routing consultation that is not captured in ScholarOne — a governance and audit gap. [INFERRED]
- **Gap 3:** Discovery confirms that "scope" and "fit" are used interchangeably by the team but represent distinct criteria (topical scope vs. quality/fit for the journal's readership). The distinction is not formalized. [INFERRED]

---

## 4. Deep Decomposition — S2: Methodology Adequacy Check

### 4.1 Jobs to Be Done (S2)

1. **Verify that the stated methodology is described with sufficient rigor** for a quantitative statistics journal — sample size, model specification, validation approach.
2. **Identify common structural inadequacies** — missing confidence intervals, unreported assumptions, no reproducibility statement, inadequate baseline comparisons.
3. **Assess whether the methodology is appropriate to the stated research question** — a judgment that exceeds box-checking.
4. **Flag papers where the methodology is technically valid but insufficiently applied** — these require AE expertise for a borderline call.
5. **Separate technical adequacy from novelty** — this stream checks adequacy, not contribution significance (that is S3).

### 4.2 S2 Micro-Tasks Table

| Step | Micro-task | Cognitive dimension | Zone | Breakpoint risk | Evidence tag |
|------|------------|---------------------|------|-----------------|--------------|
| S2-1 | Identify stated research design (experimental, observational, simulation, etc.) | Schema recognition; classification | Routine | Low | [INFERRED] |
| S2-2 | Check for stated sample size / data source description | Completeness checklist; rule application | Routine | Low — binary: stated or not | [INFERRED] |
| S2-3 | Verify model specification is described (not just named) | Technical reading; adequacy threshold | Routine | Low for well-written papers; medium for sparse descriptions | [INFERRED] |
| S2-4 | Assess whether validation approach is present and appropriate | Domain judgment; standards knowledge | Gray zone | Medium — "appropriate" requires statistical expertise | [SCENARIO] |
| S2-5 | Check reproducibility / code / data availability statement | Completeness check; policy lookup | Routine | Low — binary against JASI policy | [ASSUMED] |
| S2-6 | Evaluate alignment between methodology and research question | Holistic judgment; coherence assessment | Judgment | High — requires subject expertise; common escalation point | [SCENARIO] |
| S2-7 | Distinguish "inadequate as submitted" from "inadequate in principle" | Expert judgment; revision feasibility | Judgment | High — affects reject vs. major-revisions routing | [INFERRED] |
| S2-8 | Draft adequacy flag summary for AE with specific evidence citations | Synthesis; evidence packaging | Gray zone | Medium — quality of flag affects AE decision efficiency | [INFERRED] |
| S2-9 | Log methodology assessment outcome to ScholarOne | Data entry | Routine | Low | [ASSUMED] |

### 4.3 S2 Lived vs. Documented Mismatch

- **Documented policy [INFERRED]:** Methodology check is described as a structured quality gate; papers below threshold are desk-rejected without entering peer review.
- **Lived reality [SCENARIO/INFERRED]:** The adequacy threshold is not a published rubric — AEs apply personal standards shaped by their sub-field training. Two AEs may disagree on whether a missing confidence interval alone warrants desk rejection. This creates inter-AE variance that is not currently tracked.
- **Gap 1:** No formal methodology checklist has been confirmed to exist. AEs operate from professional judgment, not a structured scoring instrument. [ASSUMED] The agent design must account for the possibility that codifying adequacy criteria requires a policy decision first.
- **Gap 2:** The line between S2 (adequacy) and S3 (novelty) is blurry in practice — an AE reviewing methodology may observe a novelty concern and informally merge the two assessments in one read, rather than completing them as distinct workflow steps. [INFERRED]
- **Gap 3:** The 25 min/case estimate is an average; complex quantitative papers with multiple models can take considerably longer, creating a queue backlog that informally lowers the adequacy bar during high-volume periods. [INFERRED]

---

## 5. Stream Summaries — S3 and S4

### S3: Novelty Assessment — Summary

- **Trigger:** Manuscript passes S1 (in scope) and S2 (methodology adequate) — OR runs in parallel as per current workflow. [INFERRED]
- **Cognitive demand:** Highest of the four streams. Requires familiarity with the current literature in the specific sub-domain to judge whether the claimed contribution is distinct from prior work. Involves assessing proximity to published results, whether the "delta" is meaningful, and whether framing is adequate or misleading.
- **Key pause points:**
  - Claimed contribution appears to largely restate a known result with minor parameterization change (artefact 6.3 illustrates this — Mehta's "essentially restating the 2022 Wu result with a slightly different prior").
  - Optics/framing vs. actual substance conflict: paper may have genuine novelty buried under poor framing, or strong framing over thin novelty.
  - EiC intervention on rejection letter wording: Eleanor rewrites borderline novelty rejects to avoid "blocking the line of work" — the human tone judgment is deliberate risk management. [SCENARIO]
- **Codifiability signal:** Low. Novelty is inherently relative to what the AE knows; there is no lookup table for "sufficient contribution." Reference-map generation is automatable but verdict is not.
- **Escalation breakpoint:** BP-5 (borderline novelty — substance/optics conflict requiring EiC involvement before rejection) and BP-3 (referral to EiC for rewrite of rejection language).

### S4: Plagiarism + Writing Quality Screen — Summary

- **Trigger:** All submissions; runs in parallel with S1–S3 using iThenticate integration. [SCENARIO]
- **Cognitive demand:** Moderate with a deterministic core (iThenticate produces similarity score automatically) but a significant human override layer. The 15% threshold is advisory not hard; artefact 6.1 shows 22% overall similarity where 18% is self-citation of the authors' own 2024 methodology paper — EiC overrides to send forward with a margin note. The writing quality sub-check (clarity, coherence, English proficiency) is a softer, more variable judgment.
- **Key pause points:**
  - Similarity score above 15% threshold but plausible legitimate reuse (self-citation, standard methodology section recap) — the evidence for override must be documented.
  - High similarity from undisclosed prior work or undisclosed conference version.
  - Writing quality poor enough to impede peer review — borderline between "revise before review" and "desk reject."
- **Codifiability signal:** Medium. iThenticate score retrieval is fully automatable. Override decision packaging (identify source, characterize reuse type, draft override justification) is partially automatable as structured data extraction. Final override authorization is human-only.
- **Escalation breakpoint:** BP-6 (similarity over threshold with plausible legitimate reuse requiring documented override evidence).

---

## 6. Breakpoint Inventory

| BP ID | Stream | Trigger | Operational impact | Candidate mitigation |
|-------|--------|---------|-------------------|----------------------|
| BP-1 | S1 | Manuscript domain is interdisciplinary — applies statistical methods outside JASI's core industrial focus but claims applied relevance | Routing stalls; AE consultation not captured in ScholarOne; decision latency increases | Agent generates scope evidence brief with keyword-to-taxonomy match score; human routes; outcome logged |
| BP-2 | S2 / All | AE Mehta at capacity (11 active + 2 overdue per artefact 6.2); EiC reassigns outside formal topic map | Informal reassignment not recorded in ScholarOne; creates audit gap; silent workload mismatch | Agent surfaces workload visibility dashboard; EiC makes formal reassignment; system updated |
| BP-3 | S3 | Borderline novelty rejection requires EiC to rewrite letter for reputational/field-relationship reasons (artefact 6.3) | Rejection language becomes bottleneck at EiC; throughput depends on Eleanor's availability | Draft templates with approved language variants; EiC selects and modifies rather than writing from scratch |
| BP-4 | S2 | Methodology adequacy threshold varies by AE — no shared rubric confirmed | Inter-AE variance produces inconsistent outcomes; authors may perceive unfairness | Define structured adequacy checklist through policy discovery; agent flags against checklist; AE confirms |
| BP-5 | S3 | Novelty is borderline: optics and substance conflict (e.g., strong framing over thin contribution, or genuine novel result poorly communicated) | Requires EiC consultation before desk-reject; adds latency; informal Slack deliberation (artefact 6.3) | Agent generates prior-work proximity map with citation evidence; AE/EiC compare claim vs. evidence before decision |
| BP-6 | S4 | Similarity score >15% (advisory threshold) with evidence of legitimate reuse (self-citation, recap methodology) — artefact 6.1 | Override requires documented rationale; current process relies on margin notes rather than structured audit trail | Agent packages override evidence dossier (source identification, reuse type, override justification template); human authorizes |
| BP-7 | S3 / All | Author-facing rejection letter language — borderline cases risk field-relationship damage if wording is too blunt | EiC rewrites letters manually; bottleneck; inconsistency risk if EiC unavailable | Agent generates tone-safe draft using approved language library; mandatory named human approval before send |

---

## 7. Assumptions and Confidence Notes

| Claim | Tag | Confidence | Validation action |
|-------|-----|-----------|-------------------|
| All four streams process ~1,400 submissions/year (full funnel, not serial) | [SCENARIO] | High — stated in brief | Confirm with Eleanor whether any stream is skipped for clear-out cases |
| Time estimates (10/25/20/10 min) are averages; complex cases skew significantly higher | [INFERRED] | Medium | Request actual logged time data from ScholarOne or EA records |
| AE scope taxonomy exists informally but is not documented in a coded system | [ASSUMED] | Low-Medium | Confirm with Eleanor in discovery Q&A |
| Borderline scope rate ~10% of submissions requiring informal pre-routing consultation | [INFERRED] | Low | Estimate only; request historical rejection-reason distribution from ScholarOne |
| S2 methodology checklist does not currently exist as a formal rubric | [ASSUMED] | Low-Medium | Confirm in discovery session; could change the whole S2 design |
| iThenticate is integrated with ScholarOne and reports are auto-triggered at submission | [SCENARIO] | High — stated in brief | Confirm API/export mechanism in systems discovery |
| ScholarOne REST APIs are available but schema/field dictionary is unconfirmed | [SCENARIO] | High (availability); Low (schema) | Critical blocker — see U-01 in discovery session |
| EiC rewrites borderline novelty rejection letters personally as deliberate practice | [SCENARIO] | High — stated in artefact 6.3 | No validation needed; direct artefact evidence |
| AE Tracker (Excel) is a personal artefact, not publisher-governed | [SCENARIO] | High — artefact 6.2 note confirms shadow use | Confirm governance status in discovery Q7 |
| ~770 (55%) desk-rejected; ~630 (45%) to peer review | [SCENARIO] | High — stated in brief | No validation needed |
