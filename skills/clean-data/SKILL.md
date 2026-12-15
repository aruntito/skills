---
name: clean-data
description: Clean messy data without corrupting it. Use when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. Covers: keep raw original untouched; clean in copies with scripts, not manual edits; profile first; rules written and repeatable. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Data Cleaning

Cleaning data silently is editing history. Every change needs a trail.

## The method

1. Keep raw original untouched.
2. clean in copies with scripts, not manual edits.
3. Profile first: missing, duplicates, outliers, format variants counted.
4. Rules written and repeatable.
5. ambiguous cases flagged, not guessed.
6. Validate totals and samples before and after.
7. Document transformations so anyone can reproduce.

## Rules

- Deleting duplicates without a rule deletes customers.
- Manual spreadsheet fixes do not scale or audit.
- Teach the reflex: raw preserved, rules scripted, validated.

## When to use this

Use clean-data when when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Clean messy data without corrupting it.

**Why:** Cleaning data silently is editing history. Every change needs a trail. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: Keep raw original untouched; clean in copies with scripts, not manual edits; Profile first; Rules written and repeatable; ambiguous cases flagged, not guessed; Validate totals and samples before and after; Document transformations so anyone can reproduce; Keep raw original untouched; clean in copies with scripts, not manual edits; Profile first; Rules written and repeatable; ambiguous cases flagged, not guessed; Validate totals and samples before and after; Document transformations so anyone can reproduce. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Keep raw original untouched"] --> S1["clean in copies with scripts not manual ed"] --> S2["Profile first"] --> S3["Rules written and repeatable"] --> S4["ambiguous cases flagged not guessed"] --> S5["Validate totals and samples before and aft"] --> S6["Document transformations so anyone can rep"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Keep raw original untouched.
2. clean in copies with scripts, not manual edits.
3. Profile first: missing, duplicates, outliers, format variants counted.
4. Rules written and repeatable.
5. ambiguous cases flagged, not guessed.
6. Validate totals and samples before and after.
7. Document transformations so anyone can reproduce.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Deleting duplicates without a rule deletes customers.
- Manual spreadsheet fixes do not scale or audit.
- Teach the reflex: raw preserved, rules scripted, validated.

## Finish checklist

- [ ] Keep raw original untouched
- [ ] clean in copies with scripts not manual ed
- [ ] Profile first
- [ ] Rules written and repeatable
- [ ] ambiguous cases flagged not guessed
- [ ] Validate totals and samples before and aft
- [ ] Document transformations so anyone can rep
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
