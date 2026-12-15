---
name: ci-helps
description: Set up CI that catches real problems fast. Use when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. Covers: fast checks first; slow suites parallelised; flaky tests quarantined and fixed on a clock, never retried into green; required checks protect main. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Ci That Helps

CI people ignore is worse than none; it trains merging red.

## The method

1. Fast checks first: lint, types, unit tests in minutes.
2. slow suites parallelised.
3. Flaky tests quarantined and fixed on a clock, never retried into green.
4. Required checks protect main.
5. exact head commit verified, not a stale run.
6. Cache dependencies.
7. measure CI time like product latency.
8. Failure messages say what broke and where, first line.

## Rules

- Never merge on red and hope.
- CI green is evidence, not proof of live behaviour.
- Teach the reflex: fast, required, flaky fixed.

## When to use this

Use ci-helps when when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Fast checks first"] --> S1["slow suites parallelised"] --> S2["Flaky tests quarantined and fixed on a clo"] --> S3["Required checks protect main"] --> S4["exact head commit verified not a stale run"] --> S5["Cache dependencies"] --> S6["measure CI time like product latency"] --> S7["Failure messages say what broke and where"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Fast checks first: lint, types, unit tests in minutes.
2. slow suites parallelised.
3. Flaky tests quarantined and fixed on a clock, never retried into green.
4. Required checks protect main.
5. exact head commit verified, not a stale run.
6. Cache dependencies.
7. measure CI time like product latency.
8. Failure messages say what broke and where, first line.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Never merge on red and hope.
- CI green is evidence, not proof of live behaviour.
- Teach the reflex: fast, required, flaky fixed.

## Finish checklist

- [ ] Fast checks first
- [ ] slow suites parallelised
- [ ] Flaky tests quarantined and fixed on a clo
- [ ] Required checks protect main
- [ ] exact head commit verified not a stale run
- [ ] Cache dependencies
- [ ] measure CI time like product latency
- [ ] Failure messages say what broke and where
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
