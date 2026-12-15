---
name: safe-migrations
description: Run database and data migrations without downtime or loss. Use when changing schemas, moving data, backfilling or migrating platforms. Covers: backup and proven restore before touching production data; expand then contract; reversible steps with rollback tested on staging copy; locking and long transactions measured on realistic data volume. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Migrations Safe

Migrations touch the one thing you cannot recreate: user data.

## The method

1. Backup and proven restore before touching production data.
2. Expand then contract: add new, dual-write, backfill batched, then remove old.
3. Reversible steps with rollback tested on staging copy.
4. Locking and long transactions measured on realistic data volume.
5. Verify counts and checksums after.
6. monitor errors through the window.

## Rules

- Never migrate and deploy breaking code in one step.
- Friday night is not migration time.
- Teach the reflex: backup, expand-contract, verify counts.

## When to use this

Use safe-migrations when when changing schemas, moving data, backfilling or migrating platforms. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Backup and proven restore before touching"] --> S1["Expand then contract"] --> S2["Reversible steps with rollback tested on s"] --> S3["Locking and long transactions measured on"] --> S4["Verify counts and checksums after"] --> S5["monitor errors through the window"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Backup and proven restore before touching production data.
2. Expand then contract: add new, dual-write, backfill batched, then remove old.
3. Reversible steps with rollback tested on staging copy.
4. Locking and long transactions measured on realistic data volume.
5. Verify counts and checksums after.
6. monitor errors through the window.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Never migrate and deploy breaking code in one step.
- Friday night is not migration time.
- Teach the reflex: backup, expand-contract, verify counts.

## Finish checklist

- [ ] Backup and proven restore before touching
- [ ] Expand then contract
- [ ] Reversible steps with rollback tested on s
- [ ] Locking and long transactions measured on
- [ ] Verify counts and checksums after
- [ ] monitor errors through the window
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
