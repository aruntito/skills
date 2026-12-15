---
name: readable-code
description: Write code the next person can change safely. Use when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. Covers: name things by what they mean in the domain, not how they are; small functions, one job each, early returns over deep nesting; delete dead code and commented-out blocks; comments explain why, never restate what the code already says. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Readable Code

Code is read far more than it is written. Clever is a cost, clear is a feature.

## The method

1. Name things by what they mean in the domain, not how they are implemented.
2. Small functions, one job each, early returns over deep nesting.
3. Delete dead code and commented-out blocks; version control remembers.
4. Comments explain why, never restate what the code already says.
5. Match the codebase's existing patterns before inventing new ones.
6. If a function needs a paragraph to explain, split it until it does not.

## Rules

- Working code nobody dares to touch is technical debt with interest.
- Review for readability with the same seriousness as correctness.
- Teach the reflex: names carry meaning, functions stay small.

## When to use this

Use readable-code when when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Name things by what they mean in the domai"] --> S1["Small functions one job each early returns"] --> S2["Delete dead code and commentedout blocks"] --> S3["Comments explain why never restate what th"] --> S4["Match the codebases existing patterns befo"] --> S5["If a function needs a paragraph to explain"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Name things by what they mean in the domain, not how they are implemented.
2. Small functions, one job each, early returns over deep nesting.
3. Delete dead code and commented-out blocks; version control remembers.
4. Comments explain why, never restate what the code already says.
5. Match the codebase's existing patterns before inventing new ones.
6. If a function needs a paragraph to explain, split it until it does not.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Working code nobody dares to touch is technical debt with interest.
- Review for readability with the same seriousness as correctness.
- Teach the reflex: names carry meaning, functions stay small.

## Finish checklist

- [ ] Name things by what they mean in the domai
- [ ] Small functions one job each early returns
- [ ] Delete dead code and commentedout blocks
- [ ] Comments explain why never restate what th
- [ ] Match the codebases existing patterns befo
- [ ] If a function needs a paragraph to explain
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
