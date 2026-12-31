---
name: clean-sheets
description: "Build spreadsheets others can trust and maintain. Use when modelling finances, trackers, reports or inheriting a workbook nobody understands. Covers inputs, calculations and outputs separated and labelled; one formula pattern per column; no hidden hardcodes inside formulas; named ranges for key assumptions. For anyone doing clean sheets with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.1.0"
---

# Spreadsheet Clean

A spreadsheet is software with worse tooling. Treat it that way.

## The method

1. Inputs, calculations and outputs separated and labelled.
2. One formula pattern per column.
3. No hidden hardcodes inside formulas.
4. Named ranges for key assumptions.
5. Sources and dates noted.
6. Checks row: totals reconcile, errors flagged visibly.
7. Version and change log for shared models.

## Rules

- Colour is not documentation.
- If only you understand it, it is a liability.
- Teach the reflex: separated, consistent, checked.

## Life reflex

One table, clear headers, no merged cells, formulas consistent, totals checked. Source and date on sheet, inputs separated from calculations.

## When to use this

Use clean-sheets when modelling finances, trackers, reports or inheriting a workbook nobody understands. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build spreadsheets others can trust and maintain.

**Why:** A spreadsheet is software with worse tooling. Treat it that way. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when modelling finances, trackers, reports or inheriting a workbook nobody understands, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Inputs, calculations and outputs separated and labelled. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when modelling finances, trackers, reports or inheriting a workbook nobody understands. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Inside the workbook itself, where inputs, calculations and outputs sit in labelled areas, one formula pattern runs down each column, key assumptions live in named ranges, and the checks row shows totals reconciling or errors flagged in the open. For a shared model, sources, dates and the version and change log belong in that same file.

**Why yes:** Because colour is not documentation, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A one-off personal calculation nobody will reopen can be as scruffy as you like. A shared finance model, tracker or report built on hidden hardcodes, inconsistent formulas and colour as documentation becomes a liability the moment someone else inherits it, because only you understanding it is the risk.

## Diagram

```mermaid
flowchart TD
    S0["Inputs calculations and outputs separated"] --> S1["One formula pattern per column"] --> S2["no hidden hardcodes inside formulas"] --> S3["Named ranges for key assumptions"] --> S4["sources and dates noted"] --> S5["Checks row"] --> S6["Version and change log for shared models"]
```

Read it top to bottom. Each box in clean sheets must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are modelling finances, trackers, reports or inheriting a workbook nobody understands. A careful run:

1. Inputs, calculations and outputs separated and labelled..
2. One formula pattern per column..
3. No hidden hardcodes inside formulas..
4. Named ranges for key assumptions..
5. Sources and dates noted..
6. Checks row: totals reconcile, errors flagged visibly..
7. Version and change log for shared models..

The output is the clean-sheets result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: colour is not documentation.
- Ignoring this rule: if only you understand it, it is a liability.
- Ignoring this rule: teach the reflex: separated, consistent, checked.

## Finish checklist

- [ ] Inputs, calculations and outputs separated and labelled
- [ ] One formula pattern per column
- [ ] No hidden hardcodes inside formulas
- [ ] Named ranges for key assumptions
- [ ] Sources and dates noted
- [ ] Checks row: totals reconcile, errors flagged visibly
- [ ] Version and change log for shared models
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 7. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 10. Description length: 386 characters, written to trigger this skill and not its neighbours.

Plain rule for clean sheets: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build spreadsheets others can trust and maintain.

Start here: Inputs, calculations and outputs separated and labelled.

You need before starting: the actual clean sheets request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the clean sheets work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Inputs, calculations and outputs separated and labelled | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Version and change log for shared models | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (inputs, calculations and outputs separated and labelled.) because the output already looks finished.
- Rushing past step 2 (one formula pattern per column.) because the output already looks finished.
- Rushing past step 3 (no hidden hardcodes inside formulas.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For clean-sheets, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (inputs, calculations and outputs separated and labelled), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches clean sheets and anyone else sees the result, no. For a private draft nobody will act on, do step one (inputs, calculations and outputs separated and labelled) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For clean-sheets, the risky gap is usually: colour is not documentation.

**How do I know it worked?** The last step is done and evidenced: version and change log for shared models. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use clean-sheets when the request sounds like: "this work comes up", "help me with clean sheets", or any task where skipping inputs, calculations and outputs separated and labelled would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For clean-sheets, the evidence must cover the final step: version and change log for shared models.

## Before and after

Before: inputs, calculations and outputs separated and labelled skipped, output looks finished, mistakes surface late.
After clean-sheets: version and change log for shared models is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair clean-sheets with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
