# Iteration 1 — Claude Code output

> Build input: `prompt.md` (Agent Purpose Document only — no other files loaded)

---

## 1. What Claude Code produced

| Deliverable | Path | Notes |
|---|---|---|
| Package init | `src/jasi_novelty_agent/__init__.py` | Version marker |
| Domain models | `src/jasi_novelty_agent/models.py` | `Claim`, `Reference`, `ProximityEntry`, `SignalFlag`, `CrossrefCoverageNote`, `EvidencePack`, `RationaleTemplate`, `AuditRecord`, `NoveltyFlag` enum, `DecisionOutcome` enum |
| A2 Crossref client | `src/jasi_novelty_agent/crossref_client.py` | Full working implementation: DOI lookup, title fallback, batch enrichment, coverage note, rate-limiting, E1 logging |
| A7 Pack assembler | `src/jasi_novelty_agent/pack_assembler.py` | `assemble_evidence_pack()` + `validate_pack_completeness()`; E1/E2/E3 escalation logging |
| A9 Audit logger | `src/jasi_novelty_agent/audit_logger.py` | `AuditLogStore` Protocol, `InMemoryAuditLogStore` (tests only), `build_audit_record()`, `log_decision()` with flag-blocking guard |
| Blocked stubs | `src/jasi_novelty_agent/stubs.py` | Protocol stubs for A1, A3, A4/A5/A6, A8 — each raises `NotImplementedError` with explicit blocker description |
| KPI / escalation constants | `src/jasi_novelty_agent/constants.py` | All KPI targets, escalation trigger definitions, failure mode codes |
| Tests — models | `src/tests/test_models.py` | 24 tests |
| Tests — Crossref | `src/tests/test_crossref_client.py` | 14 tests (all mocked; no live network) |
| Tests — audit | `src/tests/test_audit_logger.py` | 17 tests |
| Tests — assembler | `src/tests/test_pack_assembler.py` | 13 tests |
| Tests — stubs | `src/tests/test_stubs.py` | 5 tests |
| Package config | `src/pyproject.toml` | pytest paths, no external runtime deps |
| Path fix | `src/conftest.py` | Adds `src/` to `sys.path` |

**Test result: `pytest tests/ -v` → 73 passed in 0.24s**

---

## 2. What Claude Code built vs. what the APD promised

### Built confidently (unblocked)

- **A2 — Crossref reference verification:** Fully implemented. DOI extraction, Crossref API call, title-fallback search, `match_confidence` field, coverage note, >20% miss rate escalation (E1). The APD was sufficient for this activity.
- **A7 — Evidence pack assembly:** Fully implemented. `assemble_evidence_pack()` aggregates all A1–A6 outputs, enforces blank `ae_verdict` and `reasoning` fields, generates coverage note, logs E1/E2/E3 escalations at assembly time.
- **A9 — Audit record schema + in-memory logger:** `AuditRecord` dataclass and `InMemoryAuditLogStore` built. The `log_decision()` function enforces that unchecked flags block the decision log. Production write destination stubbed.
- **Domain models (all entities):** `Claim`, `Reference`, `ProximityEntry`, `SignalFlag`, `EvidencePack`, `RationaleTemplate`, `AuditRecord` — all typed, all with structural invariants (e.g. `ae_verdict` and `reasoning` must be empty strings at creation).

### Stubbed (blocked — Protocol stubs with NotImplementedError)

- **A1 — Manuscript ingestion + claim extraction:** `ManuscriptIngestionService` Protocol. Blocked on ScholarOne API schema.
- **A3 — Proximity map builder:** `ProximityMapBuilder` Protocol. Blocked on A1 + unspecified algorithm and threshold.
- **A4/A5/A6 — Novelty flag generation:** `NoveltyFlagGenerator` Protocol. Blocked on A3 + unspecified numeric thresholds for SMALL_DELTA_RISK, OPTICS_RISK_VENUE.
- **A8 — Rationale template generation:** `RationaleTemplateGenerator` Protocol. Blocked on approved language stubs and AI governance policy.
- **A9 production write:** `AuditLogStore` Protocol only. Blocked on audit log destination.
- **Workflow orchestration:** Not created. ScholarOne event schema not in the document.

---

## 3. Spec ambiguities Claude Code had to resolve

| # | Location in APD | Ambiguity | Call made |
|---|---|---|---|
| A1 | §3 A2 | `match_confidence` scale not defined — the APD uses it as an output field but gives no range, no threshold, no calculation method | Assumed Crossref raw score normalised 0.0–1.0; `CROSSREF_SCORE_THRESHOLD = 0.35` (conservative). Labelled as assumption in source. Must be validated against real editorial data. |
| A2 | §3 A5 | "exceeds a deterministic threshold" — the threshold value for `SMALL_DELTA_RISK` is never given; the APD calls it "deterministic" but does not define it | Activity stubbed; no threshold assumed. Gap surfaced as a question. |
| A3 | §3 A6 | "claim overlap is high" — no numeric definition given; cannot write a deterministic trigger without a number | Activity stubbed; gap surfaced. |
| A4 | §3 A6 | "same venue/year" — does "same venue" mean same ISSN, same journal short name, same publisher? Does "same year" allow ±1 tolerance? | Activity stubbed; gap surfaced. |
| A5 | §3 A3 | `proximity_score_raw` field named in output but no algorithm given — cosine similarity? keyword overlap? citation graph? What is the range? | `ProximityEntry.proximity_score_raw` typed `float` with no bounds. Algorithm left entirely to the real A3 implementation. |
| A6 | §8 buildability | "A9 audit trail write destination undefined" — the document says write schema is buildable but does not specify target system; it also says "immutable post-write" without defining the immutability mechanism | `AuditLogStore` Protocol pattern: `InMemoryAuditLogStore` for tests; production implementation deferred. |
| A7 | §3 A9 trigger | "AE or EiC records decision in ScholarOne (decision state change event)" — no event format, no polling interval, no webhook schema given | No event-listener or orchestration layer built. Trigger mechanism is an open gap. |

---

## 4. Gaps that would break at iteration-2 scale

| # | Gap | Risk |
|---|---|---|
| G1 | `CROSSREF_SCORE_THRESHOLD = 0.35` is an assumption | A 0.35 threshold may accept poor title matches or reject valid ones — editorial accuracy at risk without calibration against real JASI reference lists |
| G2 | A3 proximity scoring algorithm is entirely undefined | Iteration 2 cannot run A3→A4→A5→A6 pipeline without an explicit algorithm choice. This is the core value-generating path. |
| G3 | No workflow orchestration | The agent has no way to receive the "submission enters S3 queue" trigger or the "AE records decision" trigger. Without this, the agent cannot operate end-to-end even when A1 is unblocked. |
| G4 | `proximity_score_raw` has no defined range or normalisation | Any downstream threshold (SMALL_DELTA_RISK, OPTICS_RISK_VENUE) will be meaningless until the score range is fixed. |
| G5 | A8 language stubs are entirely absent | The rationale template has blank `language_stubs: list[str]` — the governance and editorial team must define these before A8 can generate anything useful, even as a template. |
| G6 | A1 stub raises NotImplementedError — entire claim-extraction path is unreachable | A3, A5, A6, and the core S3 value story all depend on A1. Until ScholarOne Q1 is resolved, no end-to-end pipeline test is possible. |
