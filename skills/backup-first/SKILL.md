---
name: backup-first
description: "Protect data before any destructive or irreversible operation. Use before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. Covers Name exactly what will be destroyed; Prove the backup exists and restores.** A backup never tested is a; Confirm ownership and authority; Prefer reversible first. For anyone doing backup first with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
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

## Operator reflex

Before destructive or production work, make a fresh backup, prove restore path, keep rollback ready, and verify backup contents, not just creation.

## When to use this

Use backup-first when before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Protect data before any destructive or irreversible operation.

**Why:** Irreversible actions feel fast right up until they are wrong. The backup you skip is the one you needed. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** At the backup location itself, with its size, date and a sample restore or checksum proving it opens, plus the trash, archive or snapshot you can still roll back to. The deletion record listing exact paths, tables, branches and counts, with the reason and backup location, is what future you will search for first.

**Why yes:** Because no backup, no delete. No exceptions for "it is probably fine", and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Regenerable build output or cache, where the source is safe and recreating it is trivial, does not need the full ceremony. For production data, the only copy of a file, or a shared branch, skipping the restore proof because it is probably fine is how a fast cleanup becomes permanent loss.

## Diagram

```mermaid
flowchart TD
    S0["Name exactly what will be destroyed"] --> S1["Prove the backup exists and restores A bac"] --> S2["Confirm ownership and authority"] --> S3["Prefer reversible first"] --> S4["One batch verified"] --> S5["Record what was removed"]
```

Read it top to bottom. Each box in backup first must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are before deleting files, dropping tables, migrating production data, resetting accounts, force-pushing, or any action that cannot be undone. A careful run:

1. **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies..
2. **Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum..
3. **Confirm ownership and authority:** it is yours to delete, and the owner approved this exact scope, not a similar one..
4. **Prefer reversible first:** move to trash, rename, archive, soft-delete, snapshot. Hard delete is the last step, days later if possible..
5. **One batch, verified:** do a small first batch, verify the result, then continue. Bulk destructive runs amplify one mistake..
6. **Record what was removed:** list, date, reason, backup location. Future you will ask..

The output is the backup-first result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: no backup, no delete. No exceptions for "it is probably fine".
- Ignoring this rule: a success message is not proof the right thing was deleted. Verify what remains and what is gone.
- Ignoring this rule: teach the reflex in one line: scope it, back it up, prove restore, then delete.

## Finish checklist

- [ ] **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies
- [ ] **Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum
- [ ] **Confirm ownership and authority:** it is yours to delete, and the owner approved this exact scope, not a similar one
- [ ] **Prefer reversible first:** move to trash, rename, archive, soft-delete, snapshot. Hard delete is the last step, days later if possible
- [ ] **One batch, verified:** do a small first batch, verify the result, then continue. Bulk destructive runs amplify one mistake
- [ ] **Record what was removed:** list, date, reason, backup location. Future you will ask
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 6. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 9. Description length: 453 characters, written to trigger this skill and not its neighbours.

Plain rule for backup first: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Protect data before any destructive or irreversible operation.

Start here: **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies.

You need before starting: the actual backup first request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the backup first work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: **Record what was removed:** list, date, reason, backup location. Future you will ask | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies.) because the output already looks finished.
- Rushing past step 2 (**Prove the backup exists and restores.** A backup never tested is a hope. Check size, date and a sample restore or checksum.) because the output already looks finished.
- Rushing past step 3 (**Confirm ownership and authority:** it is yours to delete, and the owner approved this exact scope, not a similar one.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For backup-first, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches backup first and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For backup-first, the risky gap is usually: no backup, no delete. No exceptions for "it is probably fine".

**How do I know it worked?** The last step is done and evidenced: **Record what was removed:** list, date, reason, backup location. Future you will ask. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use backup-first when the request sounds like: "this work comes up", "help me with backup first", or any task where skipping **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For backup-first, the evidence must cover the final step: **Record what was removed:** list, date, reason, backup location. Future you will ask.

## Before and after

Before: **Name exactly what will be destroyed:** paths, tables, records, branches, counts. Vague scope is how the wrong thing dies skipped, output looks finished, mistakes surface late.
After backup-first: **Record what was removed:** list, date, reason, backup location. Future you will ask is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair backup-first with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
