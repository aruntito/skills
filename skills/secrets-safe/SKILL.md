---
name: secrets-safe
description: Handle passwords, keys and tokens without leaking them. Use when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. Covers: secrets live in a vault or secret manager, never in code, chat,; one secret per environment and purpose; least privilege and expiry on every key; rotate on people leaving, suspected exposure, or anything pasted. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Secrets Hygiene

A leaked secret does not expire on its own. It works until someone rotates it, and attackers check first.

## The method

1. Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots.
2. One secret per environment and purpose; production keys never on laptops.
3. Least privilege and expiry on every key; unused keys get deleted.
4. Rotate on people leaving, suspected exposure, or anything pasted somewhere public.
5. Scan repos and history for committed secrets; rotation first, cleanup second.
6. Share access, not values: invite to the vault instead of sending the password.

## Rules

- Deleting a leaked key from git history does not unleak it. Rotate.
- If an AI or tool asks for a raw secret in chat, refuse and use secure entry.
- Teach the reflex: vault, least privilege, rotate on exposure.
