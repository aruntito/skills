---
name: backup-first
description: Protect data before any destructive or irreversible operation. Use before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. Covers: Name exactly what will be destroyed; Prove the backup exists and restores.** A backup never tested is a; Confirm ownership and authority; Prefer reversible first. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Backup Before You Delete

Irreversible actions feel fast right up until they are wrong. The backup you skip is the one you needed.

## The mistake this prevents

Deleting the wrong folder, migrating production without a restore point, force-pushing over someone's work, cleaning up "old" files that were the only copy. Confidence is not a backup.

## Before anything irreversible

1. **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies.
2. **Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum.
3. **Confirm ownership and authority:** it is yours to delete, and the owner approved this exact scope, not a similar one.
4. **Prefer reversible first:** move to trash, rename, archive, soft-delete, snapshot. Hard delete is the last step, days later if possible.
5. **One batch, verified:** do a small first batch, verify the result, then continue. Bulk destructive runs amplify one mistake.
6. **Record what was removed:** list, date, reason, backup location. Future you will ask.

## Rules

- No backup, no delete. No exceptions for "it is probably fine".
- A success message is not proof the right thing was deleted. Verify what remains and what is gone.
- Teach the reflex in one line: scope it, back it up, prove restore, then delete.

## When to use this

Use backup-first when before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Protect data before any destructive or irreversible operation.

**Why:** Irreversible actions feel fast right up until they are wrong. The backup you skip is the one you needed. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: **Name exactly what will be destroyed; **Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum; **Confirm ownership and authority; **Prefer reversible first; **One batch, verified; **Record what was removed; **Name exactly what will be destroyed; **Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum; **Confirm ownership and authority; **Prefer reversible first; **One batch, verified; **Record what was removed. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Name exactly what will be destroyed"] --> S1["Prove the backup exists and restores A bac"] --> S2["Confirm ownership and authority"] --> S3["Prefer reversible first"] --> S4["One batch verified"] --> S5["Record what was removed"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies.
2. **Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum.
3. **Confirm ownership and authority:** it is yours to delete, and the owner approved this exact scope, not a similar one.
4. **Prefer reversible first:** move to trash, rename, archive, soft-delete, snapshot. Hard delete is the last step, days later if possible.
5. **One batch, verified:** do a small first batch, verify the result, then continue. Bulk destructive runs amplify one mistake.
6. **Record what was removed:** list, date, reason, backup location. Future you will ask.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- No backup, no delete. No exceptions for "it is probably fine".
- A success message is not proof the right thing was deleted. Verify what remains and what is gone.
- Teach the reflex in one line: scope it, back it up, prove restore, then delete.

## Finish checklist

- [ ] Name exactly what will be destroyed
- [ ] Prove the backup exists and restores A bac
- [ ] Confirm ownership and authority
- [ ] Prefer reversible first
- [ ] One batch verified
- [ ] Record what was removed
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 12. Skipping one is a named decision, not a shortcut.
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

## Quick start

In one line: Protect data before any destructive or irreversible operation.

Start here: **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies.

You need before starting: the real request, the real audience or user, access to the place where the work lives, and permission for any step that sends, publishes, pays or deletes.

You get at the end: the finished work, the evidence it was checked, the open risks named, and the next step with an owner.

## Do and do not

| Do | Do not |
| --- | --- |
| Follow the steps in order and keep evidence | Skip steps silently and hope |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Stop and ask when permission is missing | Push through irreversible steps |

## Common mistakes

- No backup, no delete. No exceptions for "it is probably fine".
- A success message is not proof the right thing was deleted. Verify what remains and what is gone.
- Teach the reflex in one line: scope it, back it up, prove restore, then delete.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
