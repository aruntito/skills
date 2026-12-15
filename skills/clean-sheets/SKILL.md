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
