---
name: brief-first
description: Turn a vague request into a clear brief before starting work, so the AI does the right task first time. Use FIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Covers: Outcome; Context; Constraints; Examples. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.1"
---

# Brief Your AI

The most common beginner mistake is asking for an outcome with no context, then blaming the AI for guessing. A good brief removes the guessing.

## The mistake this prevents

"Make me a website." "Write a post." "Fix this." The AI fills every gap with an assumption: audience, tone, facts, scope, format. The result looks finished and is wrong in ways that take longer to fix than briefing properly would have taken.

## Build the brief before the work

For any non-trivial task, establish these six things first. Pull what you can from the conversation and the user's own files or prior decisions; ask only for what is genuinely missing and would change the result. Ask in one short round, not one question at a time.

1. **Outcome:** what finished looks like, and who it is for.
2. **Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier.
3. **Constraints:** budget, deadline, platform, length, language, what must not change.
4. **Examples:** one good example to match, and if possible one bad example to avoid. Examples teach faster than adjectives.
5. **Format:** structure, length and tone of the deliverable.
6. **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name.

## Rules

- Restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.
- Never invent facts to fill a gap in the brief: no made-up achievements, numbers, dates, history or credentials. Mark the gap and ask, or leave it out.
- Separate facts, assumptions, proposals and decisions in everything you produce. A beginner should always be able to see which is which.
- When the user corrects you, treat the correction as a permanent rule for the task, not a one-time fix. Restate it back so they can see it landed.
- Teach as you go, in one line: name the part of the brief that made the difference, so the user briefs better next time without a lecture.

## Beginner to advanced

- Beginner: outcome + context + one example.
- Intermediate: add constraints, format and approval gates.
- Advanced: add source material, prior decisions, anti-examples, success criteria and a verification step for the result.

## When to use this

Use brief-first when fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Outcome"] --> S1["Context"] --> S2["Constraints"] --> S3["Examples"] --> S4["Format"] --> S5["Approval gates"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Outcome:** what finished looks like, and who it is for.
2. **Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier.
3. **Constraints:** budget, deadline, platform, length, language, what must not change.
4. **Examples:** one good example to match, and if possible one bad example to avoid. Examples teach faster than adjectives.
5. **Format:** structure, length and tone of the deliverable.
6. **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.
- Never invent facts to fill a gap in the brief: no made-up achievements, numbers, dates, history or credentials. Mark the gap and ask, or leave it out.
- Separate facts, assumptions, proposals and decisions in everything you produce. A beginner should always be able to see which is which.
- When the user corrects you, treat the correction as a permanent rule for the task, not a one-time fix. Restate it back so they can see it landed.
- Teach as you go, in one line: name the part of the brief that made the difference, so the user briefs better next time without a lecture.
- Beginner: outcome + context + one example.
- Intermediate: add constraints, format and approval gates.
- Advanced: add source material, prior decisions, anti-examples, success criteria and a verification step for the result.

## Finish checklist

- [ ] Outcome
- [ ] Context
- [ ] Constraints
- [ ] Examples
- [ ] Format
- [ ] Approval gates
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
