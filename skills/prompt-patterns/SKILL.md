---
name: prompt-patterns
description: Use proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. Covers: role, task, context, constraints, format, examples; few-shot examples beat long explanations of style or format; ask for structured output when software consumes it; chain big tasks into steps with checks between, not one mega prompt. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Prompt Patterns

Prompting is specification writing. Patterns turn luck into repeatability.

## The method

1. Role, task, context, constraints, format, examples: the reliable skeleton.
2. Few-shot examples beat long explanations of style or format.
3. Ask for structured output when software consumes it; validate the structure.
4. Chain big tasks into steps with checks between, not one mega prompt.
5. Test prompts like code: cases, expected output, regression on change.
6. Version prompts; silent edits change behaviour invisibly.

## Rules

- A prompt that worked once in chat is not a production prompt.
- Examples are the strongest instruction you can give.
- Teach the reflex: skeleton, examples, structure, tests.

## When to use this

Use prompt-patterns when proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Role task context constraints format examp"] --> S1["Fewshot examples beat long explanations of"] --> S2["Ask for structured output when software co"] --> S3["Chain big tasks into steps with checks bet"] --> S4["Test prompts like code"] --> S5["Version prompts"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Role, task, context, constraints, format, examples: the reliable skeleton.
2. Few-shot examples beat long explanations of style or format.
3. Ask for structured output when software consumes it; validate the structure.
4. Chain big tasks into steps with checks between, not one mega prompt.
5. Test prompts like code: cases, expected output, regression on change.
6. Version prompts; silent edits change behaviour invisibly.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A prompt that worked once in chat is not a production prompt.
- Examples are the strongest instruction you can give.
- Teach the reflex: skeleton, examples, structure, tests.

## Finish checklist

- [ ] Role task context constraints format examp
- [ ] Fewshot examples beat long explanations of
- [ ] Ask for structured output when software co
- [ ] Chain big tasks into steps with checks bet
- [ ] Test prompts like code
- [ ] Version prompts
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
