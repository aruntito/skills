---
name: ab-tests
description: Run A/B tests that produce decisions, not noise. Use when testing pricing, pages, onboarding or features, or when results look too good. Covers: hypothesis, primary metric and minimum effect written before launch; sample size and duration calculated; no peeking and stopping early on luck; one change per test. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Ab Testing

Most A/B tests are underpowered stories. Design for a decision before starting.

## The method

1. Hypothesis, primary metric and minimum effect written before launch.
2. Sample size and duration calculated.
3. no peeking and stopping early on luck.
4. One change per test.
5. segments defined in advance.
6. Ship, iterate or kill based on result.
7. record it either way.
8. Guardrail metrics watched: refunds, complaints, performance.

## Rules

- Statistical significance is not business significance.
- Testing tiny traffic produces confident nonsense.
- Teach the reflex: hypothesis first, powered, decided.

## When to use this

Use ab-tests when when testing pricing, pages, onboarding or features, or when results look too good. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Hypothesis primary metric and minimum effe"] --> S1["Sample size and duration calculated"] --> S2["no peeking and stopping early on luck"] --> S3["One change per test"] --> S4["segments defined in advance"] --> S5["Ship iterate or kill based on result"] --> S6["record it either way"] --> S7["Guardrail metrics watched"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Hypothesis, primary metric and minimum effect written before launch.
2. Sample size and duration calculated.
3. no peeking and stopping early on luck.
4. One change per test.
5. segments defined in advance.
6. Ship, iterate or kill based on result.
7. record it either way.
8. Guardrail metrics watched: refunds, complaints, performance.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Statistical significance is not business significance.
- Testing tiny traffic produces confident nonsense.
- Teach the reflex: hypothesis first, powered, decided.

## Finish checklist

- [ ] Hypothesis primary metric and minimum effe
- [ ] Sample size and duration calculated
- [ ] no peeking and stopping early on luck
- [ ] One change per test
- [ ] segments defined in advance
- [ ] Ship iterate or kill based on result
- [ ] record it either way
- [ ] Guardrail metrics watched
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
