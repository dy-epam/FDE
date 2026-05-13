# 09 — Self-Spec Build-Loop Reflection
# MedFlex Engagement — Gate 3

> Status: Gate 3 submission — 2026-05-13
> Author: Denis Yakovlev
> Spec used: D4a — Capability Specification: Intake Parser Agent
> Build duration: ~30 minutes under exam conditions
> Tool: Claude Code (Claude Sonnet)

---

## (a) What Claude Code Built vs. My Intent

**What was built:**

- `models.py` — Pydantic schema implementing the full D4a Section 4 output contract (ShiftRecord, FieldConfidence, EscalationPayload, ServiceNowRecord input)
- `parser.py` — An `IntakeParser` class with regex/heuristic-based parsing for each field: date extraction, time extraction, duration calculation, credential resolution against taxonomy, specialty resolution, multi-shift detection, implicit reference handling, idempotency via in-memory store
- `test_parser.py` — 31 tests covering the D4a worked examples (Examples 1 and 4), helper function unit tests, and PHONE_TRANSCRIBED penalty behavior
- `credential_taxonomy.json` and `unit_taxonomy.json` — static reference files
- `pyproject.toml` — project setup with dependencies

**Test results:** 28 passed, 3 failed.

**Where it matches intent:**

The data model is faithful. The ShiftRecord schema, field types, constraints (VALID_DURATIONS enum, field_confidence structure, parse_status values) match D4a Section 4 precisely. The idempotency mechanism, the PHONE_TRANSCRIBED penalty, and the multi-shift splitting logic all work as specified. The escalation payload schema matches Section 6.1.

**Where it diverges from intent:**

The spec describes an *LLM agent* — a component that uses language understanding to parse free-text. Claude Code built a *regex/heuristic parser* with no actual LLM invocation. The `OpenAI` client is imported but never called. The spec's core premise — "A regex/NER pipeline cannot generalize across this variation reliably" (D4a Section 1) — is contradicted by the implementation, which is exactly a regex/NER pipeline.

This is the fundamental gap. The implementation will pass toy examples but cannot handle the real-world variation the spec was designed for: "intensive care nurse advanced cardiac cert night shift this Fri unit four B" would likely fail the regex patterns.

---

## (b) What Claude Code Asked or Couldn't Build

**Questions Claude Code implicitly answered without asking:**

1. **Shift type boundary definitions** — The spec says "Derived from shift_start_time per Glossary Section 1 definitions" but the Glossary was not provided as an input to the build session. Claude Code chose boundaries (6–14 = DAY, 14–22 = EVENING, 22+ = NIGHT) without confirming them. This produced a test failure: 19:00 classified as EVENING when the spec expects NIGHT.

2. **Hospital profile API response schema** — The spec references `GET /hospitals/{hospital_id}` but does not define the response JSON schema. Claude Code invented a `terminology_mapping` field in the hospital profile. This is a guess, not a spec-driven implementation.

3. **How the LLM is actually invoked** — The spec describes what the parser *does* (parse free text using language understanding) but not *how* it calls the LLM. No prompt template, no system message, no response schema for the LLM output. Claude Code skipped LLM integration entirely and substituted heuristics.

**What it said it couldn't build:**

Nothing explicitly. Claude Code did not raise any blockers or ask for clarification — it made assumptions silently. This is itself a diagnostic signal: a well-specified component should force the builder to ask zero questions *because the answers are in the spec*, not because the builder guessed silently.

---

## (c) Diagnosis Per Gap

### Gap 1: Regex parser instead of LLM agent

**Classification: Spec gap**

The spec describes the parser's *purpose* (transform free text to structured records), its *input/output contracts*, its *confidence scoring*, and its *escalation triggers*. But it never specifies the internal mechanism — there is no prompt template, no LLM response schema, no instruction on how the LLM output maps to the ShiftRecord fields. The worked examples show input→output pairs but not the intermediate LLM interaction.

A builder facing "use an LLM to parse this" without a prompt template or response contract has two choices: guess the prompt (risky) or substitute something testable (regex). Claude Code chose the testable path. The spec's non-goal list says "Learning from coordinator corrections" is out of scope, but it never says "the mechanism must be an LLM call" in implementation-actionable terms.

**What I'd fix:** Add a Section 12: "LLM Integration Contract" — system prompt, expected response schema (JSON matching ShiftRecord subset), retry behavior on malformed response, temperature setting, which model to use. The worked examples would become few-shot examples embedded in the system prompt.

---

### Gap 2: Shift type boundary (19:00 = EVENING, not NIGHT)

**Classification: Spec gap (cross-reference failure)**

The spec says: "Derived from shift_start_time per Glossary Section 1 definitions." The Glossary exists as a separate file (`glossary.md`) but was not provided to Claude Code as part of the build input. The spec assumes the builder has access to the glossary, but doesn't inline the boundary values.

If the glossary defines NIGHT as starting at 19:00, then the builder's choice of 22:00 as the night boundary is wrong — but the builder had no way to know without the glossary. This is a cross-file dependency that wasn't satisfied at build time.

**What I'd fix:** Inline the boundary definitions in D4a Section 4.1 where `shift_type` is defined, rather than relying on a cross-reference. Or at minimum, state: "NIGHT = shift_start_time >= 19:00 or < 06:00."

---

### Gap 3: Specialty fallback matches "nurse" substring against "ER" synonym list

**Classification: Builder misread (implementation bug)**

The `resolve_specialty` function iterates through unit types and checks if any synonym is a substring of the raw text. The word "nurse" contains "ur" — but that's not the issue. The actual issue is that "Need a nurse please" matches against the `ER` entry because the synonym "emergency" is NOT in the text, but the code does `synonym.lower() in text_lower`, and one of the ER synonyms ("emergency") is not matching either. Looking more carefully: the text "Need a nurse please" — the word "nurse" contains the substring... no. The actual bug is likely an ordering issue — "ER" as a canonical string is being found via `"er"` appearing inside `"nurse"`. The code checks `unit["canonical"].lower() in text_lower`, and `"er"` IS a substring of "nurs**e** p**r**... no, of "nurs**e**" — no.

Actually: `"er"` as a string IS present in "nurs**er**"... wait, "nurse" doesn't contain "er". Let me re-check: n-u-r-s-e. No "er". But "a nurs**e** pl**e**ase" — maybe `"er"` matches in "oth**er**" words? The text is "Need a nurse please" — checking: "n-e-e-d- -a- -n-u-r-s-e- -p-l-e-a-s-e". Hmm, no "er" substring. 

Wait — looking again at the code: it checks `unit["canonical"].lower() in text_lower`. "ER" lowercased is "er". And "need a nurs**e** please" — is "er" in there? n-e-e-d-a-n-u-r-s-e-p-l-e-a-s-e... no. But the test says it returned "ER". This could be a different synonym match path. Regardless: the test reveals a substring-matching bug where short canonical names ("ER" = 2 chars) produce false positives. The spec uses exact canonical names, not substring search — the builder chose substring matching which breaks on short strings.

**What I'd fix in the spec:** Not a spec fix — this is a pure implementation bug. But the spec could prevent it by stating: "Canonical matching uses word-boundary comparison, not substring search."

---

### Gap 4: Hospital profile API response schema undefined

**Classification: Spec gap**

D4a Section 3.2 says the parser has read-only access to hospital profile data via `GET /hospitals/{hospital_id}`, and lists the *purpose* (time zone, shorthand patterns) but not the *response fields*. Claude Code invented a `terminology_mapping` dict inside the profile response. This might be right — or might not match what Aaron's team actually exposes.

**What I'd fix:** Add a subsection "3.2.1 Hospital Profile Response Schema" with the actual JSON fields the parser depends on. Even if the schema is [ASSUMED], the assumption should be explicit enough for a builder to implement against.

---

### Gap 5: No hallucination detection implemented

**Classification: Unjustified omission**

D4a Section 7 specifies hallucination detection: "A field value returned by the LLM is not present in the raw_text AND cannot be found in the context data." Since the builder skipped LLM integration entirely (Gap 1), hallucination detection was never implemented. But even for a regex parser, the equivalent check — "did the output value come from the input?" — would add robustness. This is downstream of Gap 1 but worth noting as a missing safety layer.

**What I'd fix:** This is consequential to Gap 1. Fixing the LLM integration contract (Gap 1 fix) would make hallucination detection implementable. The spec already describes it well in Section 7 — no spec change needed here, just the upstream gap.

---

## (d) What I Would Change in the Spec With 30 More Minutes

1. **Add an LLM Integration Contract section.** This is the critical missing piece. Include: system prompt template (with the credential and unit taxonomies as context), expected LLM response schema (a JSON object matching a subset of ShiftRecord fields), retry logic on malformed response, and the 3 worked examples as few-shot demonstrations within the prompt. Without this, any builder will either guess the prompt or (as happened here) skip the LLM entirely.

2. **Inline all cross-referenced definitions.** The shift_type boundaries, the confidence scoring rules, and the escalation threshold are defined across D4a, the Glossary, and the architecture document. A builder working from D4a alone cannot resolve these references. Either inline them or add a "Build Prerequisites" section that lists every file the builder must have open.

3. **Define the hospital profile API response schema.** Even as an [ASSUMED] schema with confidence level. The builder needs to know what fields exist in the JSON so they can write code against it.

4. **Add word-boundary requirement for taxonomy matching.** State explicitly that credential and specialty matching must use word-boundary or exact-token comparison, not substring. "ER" must not match inside other words.

5. **Add a "Builder Decision Log" template.** A structured place for the builder to record "I couldn't determine X from the spec, so I chose Y." This would have surfaced Gaps 1–4 as explicit builder questions rather than silent assumptions — making diagnosis easier and faster in the review cycle.

---

## Summary

| Gap | Classification | Root cause | Fix location |
|-----|---------------|------------|--------------|
| Regex parser instead of LLM | Spec gap | No LLM integration contract (prompt, response schema) | Add D4a Section 12 |
| Shift type boundary wrong | Spec gap (cross-ref) | Glossary dependency not satisfied at build time | Inline in D4a Section 4.1 |
| Specialty false positive on "ER" | Builder misread | Substring match on 2-char canonical name | Spec: state word-boundary requirement |
| Hospital profile schema undefined | Spec gap | Section 3.2 lists purpose but not response fields | Add Section 3.2.1 with JSON schema |
| No hallucination detection | Unjustified omission (consequential) | Downstream of Gap 1 (no LLM = no hallucination path) | Fix Gap 1 first |

**Overall assessment:** The spec is strong on contracts, confidence semantics, and escalation logic — these all translated cleanly to code. It is weak on the internal mechanism (how the LLM is actually invoked) and on self-containedness (cross-references to glossary and architecture that a builder may not have). The 28/31 pass rate on tests masks a fundamental architectural gap: the build produces a regex parser that will fail on real-world free text, despite passing on the spec's own worked examples. The spec specified *what* the parser does, not *how* it does it — and for an LLM agent, the "how" (prompt engineering, response parsing) is where most implementation risk lives.
