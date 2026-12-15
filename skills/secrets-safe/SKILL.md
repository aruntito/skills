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

## When to use this

Use secrets-safe when when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Secrets live in a vault or secret manager"] --> S1["One secret per environment and purpose"] --> S2["Least privilege and expiry on every key"] --> S3["Rotate on people leaving suspected exposur"] --> S4["Scan repos and history for committed secre"] --> S5["Share access not values"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots.
2. One secret per environment and purpose; production keys never on laptops.
3. Least privilege and expiry on every key; unused keys get deleted.
4. Rotate on people leaving, suspected exposure, or anything pasted somewhere public.
5. Scan repos and history for committed secrets; rotation first, cleanup second.
6. Share access, not values: invite to the vault instead of sending the password.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Deleting a leaked key from git history does not unleak it. Rotate.
- If an AI or tool asks for a raw secret in chat, refuse and use secure entry.
- Teach the reflex: vault, least privilege, rotate on exposure.

## Finish checklist

- [ ] Secrets live in a vault or secret manager
- [ ] One secret per environment and purpose
- [ ] Least privilege and expiry on every key
- [ ] Rotate on people leaving suspected exposur
- [ ] Scan repos and history for committed secre
- [ ] Share access not values
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
