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
