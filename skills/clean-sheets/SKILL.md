---
name: clean-sheets
description: Build spreadsheets others can trust and maintain. Use when modelling finances, trackers, reports or inheriting a workbook nobody understands. Covers: inputs, calculations and outputs separated and labelled; one formula pattern per column; no hidden hardcodes inside formulas; named ranges for key assumptions. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Spreadsheet Clean

A spreadsheet is software with worse tooling. Treat it that way.

## The method

1. Inputs, calculations and outputs separated and labelled.
2. One formula pattern per column.
3. no hidden hardcodes inside formulas.
4. Named ranges for key assumptions.
5. sources and dates noted.
6. Checks row: totals reconcile, errors flagged visibly.
7. Version and change log for shared models.

## Rules

- Colour is not documentation.
- If only you understand it, it is a liability.
- Teach the reflex: separated, consistent, checked.

## When to use this

Use clean-sheets when when modelling finances, trackers, reports or inheriting a workbook nobody understands. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build spreadsheets others can trust and maintain.

**Why:** A spreadsheet is software with worse tooling. Treat it that way. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: Inputs, calculations and outputs separated and labelled; One formula pattern per column; no hidden hardcodes inside formulas; Named ranges for key assumptions; sources and dates noted; Checks row; Version and change log for shared models; Inputs, calculations and outputs separated and labelled; One formula pattern per column; no hidden hardcodes inside formulas; Named ranges for key assumptions; sources and dates noted; Checks row; Version and change log for shared models. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when modelling finances, trackers, reports or inheriting a workbook nobody understands. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Inputs calculations and outputs separated"] --> S1["One formula pattern per column"] --> S2["no hidden hardcodes inside formulas"] --> S3["Named ranges for key assumptions"] --> S4["sources and dates noted"] --> S5["Checks row"] --> S6["Version and change log for shared models"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Inputs, calculations and outputs separated and labelled.
2. One formula pattern per column.
3. no hidden hardcodes inside formulas.
4. Named ranges for key assumptions.
5. sources and dates noted.
6. Checks row: totals reconcile, errors flagged visibly.
7. Version and change log for shared models.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Colour is not documentation.
- If only you understand it, it is a liability.
- Teach the reflex: separated, consistent, checked.

## Finish checklist

- [ ] Inputs calculations and outputs separated
- [ ] One formula pattern per column
- [ ] no hidden hardcodes inside formulas
- [ ] Named ranges for key assumptions
- [ ] sources and dates noted
- [ ] Checks row
- [ ] Version and change log for shared models
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 14. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Illustrative chart, effort against rework. This is a shape to think with, not measured data:

```mermaid
xychart-beta
    title "Structure early vs rework late (illustrative)"
    x-axis ["Skip steps", "Some steps", "Full method"]
    y-axis "Relative cost" 0 --> 10
    bar [9, 5, 2]
```

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.
