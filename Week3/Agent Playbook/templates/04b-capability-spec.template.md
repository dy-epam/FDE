# Capability Specification — Matching Agent

> Status: Draft v0.1
> Author: Denis Yakovlev
> Date: <DATE>
> Glossary: See `glossary.md`

## 1. Purpose & Scope

**Purpose statement**: ___

**Target workflow step**: ___

**Non-goals** (what this agent does NOT do):
- ___
- ___
- ___

## 2. Input Contract

### From Intake Parser (D4a output)

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| (matches D4a output schema) | | | |

### From Credential Filter (pre-filtered candidate list)

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| | | | |

### Context inputs

| Field | Type | Source | Description |
|-------|------|--------|-------------|
| coordinator_notes | | | |
| nurse_history | | | |
| concurrent_requests | | | |

## 3. Output Contract

### Ranked candidate list

| Field | Type | Description |
|-------|------|-------------|
| `candidate_id` | string | |
| `rank` | int | |
| `match_confidence` | float (0–1) | |
| `reasoning_trace` | string | |
| `dimension_scores` | object | |
| `flags` | string[] | |

### Match metadata

| Field | Type | Description |
|-------|------|-------------|
| `request_id` | | |
| `candidates_evaluated` | | |
| `timestamp` | | |
| `concurrency_state` | | |

## 4. Ranking Dimensions

| Dimension | Weight | Description | Data source |
|-----------|--------|-------------|-------------|
| | | | |
| | | | |
| | | | |

Weight discovery mechanism: ___

## 5. Decision Types Requiring LLM Reasoning

### D1 — Quality-risk trade-off with temporal patterns
- **Scenario**: ___
- **Why rules fail**: ___
- **Expected reasoning**: ___

### D2 — Interpreting free-text coordinator notes
- **Scenario**: ___
- **Why rules fail**: ___
- **Expected reasoning**: ___

### D3 — Cross-request priority arbitration
- **Scenario**: ___
- **Why rules fail**: ___
- **Expected reasoning**: ___

## 6. Confidence Scoring

| Level | Threshold | Meaning | Action |
|-------|-----------|---------|--------|
| High | ≥ ___ | | Auto-submit (Phase 1) or present to coordinator (Phase 0) |
| Medium | ___ – ___ | | Present to coordinator with reasoning |
| Low | < ___ | | Escalate with uncertainty flag |

## 7. Concurrency Contract

### Interaction with Reservation State Machine

- On state `IN_FLIGHT`: ___
- On state `CONFIRMED` (external): ___
- On state `WITHDRAWN`: ___
- Mid-ranking state change: ___

### Race condition handling

| Scenario | Detection | Resolution |
|----------|-----------|------------|
| Nurse confirmed elsewhere during ranking | | |
| Same nurse top-ranked for 2 concurrent requests | | |
| Hospital response during submission | | |

## 8. Escalation Triggers

| Trigger | Detection signal | Escalate to | Response SLA |
|---------|-----------------|-------------|-------------|
| Low match confidence | | | |
| Tie-breaking required | | | |
| Constraint conflict | | | |
| Coordinator note flag | | | |

## 9. Worked Examples

### Example 1: Standard high-confidence match
**Shift**: ___
**Candidates**: ___
**Expected ranking**: ___
**Reasoning**: ___

### Example 2: Coordinator note flags a nurse
**Shift**: ___
**Candidates**: ___
**Note content**: ___
**Expected behavior**: ___

### Example 3: Concurrent request competition
**Request A**: ___
**Request B**: ___
**Shared candidate**: ___
**Expected arbitration**: ___

### Example 4: Quality-risk temporal pattern
**Shift**: ___
**Candidate history**: ___
**Expected reasoning**: ___

## 10. Error Handling

| Error condition | Detection | Behavior | Fallback |
|----------------|-----------|----------|----------|
| No candidates after filtering | | | |
| All candidates low-confidence | | | |
| State machine unavailable | | | |
| Ranking timeout | | | |

## 11. Performance Requirements

| Metric | Target | Measurement |
|--------|--------|-------------|
| Latency (p95) | | |
| Ranking accuracy | | |
| Throughput (concurrent requests) | | |

## 12. Assumptions & Dependencies

| # | Item | Type | Status | Impact if unavailable |
|---|------|------|--------|---------------------|
| | | | | |
