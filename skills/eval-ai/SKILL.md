---
name: eval-ai
description: Evaluate AI output and agents with tests instead of vibes. Use when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. Covers: write cases from real tasks, including the failures you fear most; test trigger and behaviour separately; grade against criteria written before seeing output; run the same set on every model, prompt or version change. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Eval Your Ai

It felt smart in the demo is not evidence. Evals turn impressions into numbers.

## The method

1. Write cases from real tasks, including the failures you fear most.
2. Test trigger and behaviour separately: right tool chosen, then right action taken.
3. Grade against criteria written before seeing output; no self-grading by the same run.
4. Run the same set on every model, prompt or version change; keep results dated.
5. Include adversarial cases: stale info, similar names, hidden instructions, missing facts.
6. Ship thresholds: decide the pass bar before running, not after seeing scores.

## Rules

- A demo is a sample of one, chosen by the seller.
- Record failures as new cases; the suite grows where reality bites.
- Teach the reflex: real cases, pre-written criteria, dated results.

## When to use this

Use eval-ai when when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Write cases from real tasks including the"] --> S1["Test trigger and behaviour separately"] --> S2["Grade against criteria written before seei"] --> S3["Run the same set on every model prompt or"] --> S4["Include adversarial cases"] --> S5["Ship thresholds"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Write cases from real tasks, including the failures you fear most.
2. Test trigger and behaviour separately: right tool chosen, then right action taken.
3. Grade against criteria written before seeing output; no self-grading by the same run.
4. Run the same set on every model, prompt or version change; keep results dated.
5. Include adversarial cases: stale info, similar names, hidden instructions, missing facts.
6. Ship thresholds: decide the pass bar before running, not after seeing scores.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A demo is a sample of one, chosen by the seller.
- Record failures as new cases; the suite grows where reality bites.
- Teach the reflex: real cases, pre-written criteria, dated results.

## Finish checklist

- [ ] Write cases from real tasks including the
- [ ] Test trigger and behaviour separately
- [ ] Grade against criteria written before seei
- [ ] Run the same set on every model prompt or
- [ ] Include adversarial cases
- [ ] Ship thresholds
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
