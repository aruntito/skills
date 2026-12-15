---
name: migrations-safe
description: Run database and data migrations without downtime or loss. Use when changing schemas, moving data, backfilling or migrating platforms.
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
