# Agentic Solution Architecture — MedFlex

> Status: Draft v0.1
> Author: Denis Yakovlev
> Date: <DATE>

## 1. Architecture Overview

Design philosophy: ___

Autonomy ramp:
- Phase 0 (Weeks 1–4): ___
- Phase 1 (Weeks 5–8): ___
- Transition criteria: ___

## 2. System Components

### Agent 1 — Intake Parser (LLM)

- **Purpose**: ___
- **Trigger**: ___
- **Inputs**: ___
- **Outputs**: ___
- **Why LLM (not rules)**: ___
- **Specific decision examples rules can't handle**:
  1. ___
  2. ___

### Agent 2 — Matching Agent (LLM)

- **Purpose**: ___
- **Trigger**: ___
- **Inputs**: ___
- **Outputs**: ___
- **Why LLM (not rules)**: ___
- **Specific decision types**:
  - D1: ___
  - D2: ___
  - D3: ___

### Credential Validity Filter (Deterministic)

- **Purpose**: ___
- **Why NOT LLM**: ___
- **Logic**: ___

### Submission Service (Deterministic)

- **Purpose**: ___
- **Why NOT LLM**: ___

### Concurrency State Machine (Deterministic)

- **Purpose**: ___
- **States**: ___
- **Transitions**: ___
- **On confirmation**: ___
- **On withdrawal**: ___

### Escalation Queue (Deterministic + Rules)

- **Purpose**: ___
- **Priority scoring**: ___

## 3. Pipeline Flow

```
[ASCII or structured diagram here]
```

## 4. Delegation Archetype Table

| Workflow step | Component | Type | Human involvement |
|--------------|-----------|------|------------------|
| | | LLM Agent / Deterministic | None / Review / Decide |

## 5. Architecture Decision Records

### ADR-01: ___

- **Decision**: ___
- **Context**: ___
- **Alternatives considered**:
  1. ___ — rejected because: ___
  2. ___ — rejected because: ___
  3. ___ — rejected because: ___
- **Consequences**: ___
- **Revisitation conditions**: ___

### ADR-02: ___

- **Decision**: ___
- **Context**: ___
- **Alternatives considered**:
  1. ___
  2. ___
  3. ___
- **Consequences**: ___
- **Revisitation conditions**: ___

## 6. Open Design Questions

| # | Question | Confidence | Resolution path | Impact if wrong |
|---|----------|-----------|----------------|-----------------|
| 1 | | | | |
| 2 | | | | |
