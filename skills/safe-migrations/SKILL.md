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
