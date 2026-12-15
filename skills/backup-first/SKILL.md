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
