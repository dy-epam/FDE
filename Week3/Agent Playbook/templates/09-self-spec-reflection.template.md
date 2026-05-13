# Self-Spec Build-Loop Reflection

> Status: Template (to be completed live during Gate 3)
> Author: Denis Yakovlev
> Date: <DATE>
> Spec used: [D4a / D4b] (choose one)
> Build duration: 30 minutes

## Instructions (for live execution)

1. Choose ONE of your two D4 specs (04a or 04b)
2. Start a 30-minute timer
3. Give the spec to Claude Code with instruction: "Build this capability"
4. Observe: what it builds, what it asks, where it gets stuck
5. Stop at 30 minutes regardless of completion state
6. Fill in sections below honestly

---

## (a) What Was Built vs Intent

### Spec intent (1–2 sentences)
___

### What Claude Code actually produced
- Files created: ___
- Core logic implemented: ___
- Tests written: ___
- Missing from intent: ___

### Alignment assessment
___

## (b) What Claude Code Asked or Couldn't Build

| # | Question/Blocker | Category | My real-time response |
|---|-----------------|----------|----------------------|
| 1 | | Question / Couldn't build | |
| 2 | | | |
| 3 | | | |

## (c) Diagnosis Per Gap

Use FDE diagnostic taxonomy:
- **Spec gap**: Ambiguity in my spec that forced Claude Code to guess or ask
- **Builder misread**: Claude Code misinterpreted clear spec language
- **Unjustified implementation choice**: Claude Code added behavior not in spec
- **Test/environment issue**: Build infrastructure problem, not spec or builder issue

| # | Gap | Classification | Evidence (spec section vs code) | Root cause |
|---|-----|---------------|--------------------------------|------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## (d) What Would Change With 30 More Minutes

### In the spec (what I would rewrite)
1. ___
2. ___

### In the build (what I would instruct differently)
1. ___
2. ___

### Key insight
___
