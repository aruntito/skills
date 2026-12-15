---
name: docs-clear
description: Write documentation people actually use. Use for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. Covers: First screen answers; examples before explanations; headings are questions or tasks, not internal team names; date or version anything that can go stale. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Docs People Read

Unread docs and missing docs cost the same. Structure is what makes people stay.

## The method

1. **First screen answers:** what is this, who is it for, how do I start in one command.
2. Examples before explanations; working code people can copy and run.
3. Headings are questions or tasks, not internal team names.
4. Date or version anything that can go stale; delete what is wrong.
5. One canonical home per topic, linked from everywhere else.
6. Test docs by following them literally on a clean setup.

## Rules

- If setup takes more than five minutes from the README, the README is the bug.
- Write for the reader's next action, not your architecture.
- Teach the reflex: start fast, examples first, tested literally.

## When to use this

Use docs-clear when for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["First screen answers"] --> S1["Examples before explanations"] --> S2["Headings are questions or tasks not intern"] --> S3["Date or version anything that can go stale"] --> S4["One canonical home per topic linked from e"] --> S5["Test docs by following them literally on a"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **First screen answers:** what is this, who is it for, how do I start in one command.
2. Examples before explanations; working code people can copy and run.
3. Headings are questions or tasks, not internal team names.
4. Date or version anything that can go stale; delete what is wrong.
5. One canonical home per topic, linked from everywhere else.
6. Test docs by following them literally on a clean setup.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- If setup takes more than five minutes from the README, the README is the bug.
- Write for the reader's next action, not your architecture.
- Teach the reflex: start fast, examples first, tested literally.

## Finish checklist

- [ ] First screen answers
- [ ] Examples before explanations
- [ ] Headings are questions or tasks not intern
- [ ] Date or version anything that can go stale
- [ ] One canonical home per topic linked from e
- [ ] Test docs by following them literally on a
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
