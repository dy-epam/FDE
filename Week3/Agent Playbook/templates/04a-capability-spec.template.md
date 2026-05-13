# Capability Specification — Intake Parser Agent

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

### Source
- System: ___
- Format: ___
- Trigger: ___

### Input schema

| Field | Type | Required | Description | Example |
|-------|------|----------|-------------|---------|
| | | | | |

### Input assumptions

| # | Assumption | Confidence | Fallback if wrong |
|---|-----------|------------|-------------------|
| | | | |

## 3. Output Contract

### Structured Shift Record Schema

| Field | Type | Required | Description | Example |
|-------|------|----------|-------------|---------|
| | | | | |

### Parse metadata

| Field | Type | Description |
|-------|------|-------------|
| `parse_confidence` | float (0–1) | |
| `ambiguity_flags` | string[] | |
| `source_text_hash` | string | |

## 4. Confidence Scoring

| Level | Threshold | Meaning | Action |
|-------|-----------|---------|--------|
| High | ≥ ___ | | Proceed to matching |
| Medium | ___ – ___ | | Flag for review |
| Low | < ___ | | Escalate to coordinator |

Confidence factors:
1. ___
2. ___
3. ___

## 5. Escalation Triggers

| Trigger | Detection signal | Escalate to | Response SLA |
|---------|-----------------|-------------|-------------|
| Low confidence | | | |
| Missing required fields | | | |
| Duplicate detection | | | |

## 6. Worked Examples

### Example 1: Standard single-shift request
**Input**: ___
**Expected output**: ___
**Confidence**: ___
**Rationale**: ___

### Example 2: Ambiguous abbreviation
**Input**: ___
**Expected output**: ___
**Confidence**: ___
**Rationale**: ___

### Example 3: Implicit reference ("same as last Tuesday")
**Input**: ___
**Expected output**: ___
**Confidence**: ___
**Rationale**: ___

### Example 4: Multi-shift single entry
**Input**: ___
**Expected output**: ___
**Confidence**: ___
**Rationale**: ___

## 7. Error Handling

| Error condition | Detection | Behavior | Fallback |
|----------------|-----------|----------|----------|
| Malformed input | | | |
| Missing required fields | | | |
| Duplicate entry | | | |
| System unavailable | | | |

## 8. Performance Requirements

| Metric | Target | Measurement |
|--------|--------|-------------|
| Latency (p95) | | |
| Accuracy (parsed correctly) | | |
| Throughput | | |

## 9. Assumptions & Dependencies

| # | Item | Type | Status | Impact if unavailable |
|---|------|------|--------|---------------------|
| | | System / Data / Access | Available / Blocked / Unknown | |
