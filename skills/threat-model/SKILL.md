---
name: threat-model
description: Threat model a feature or system before building it. Use when designing anything with users, money, data or public exposure, or reviewing where an attacker would actually go. Covers: list assets; list actors; walk each entry point; for each threat name impact and likelihood. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Threat Model

Security added after launch is archaeology. Threat modelling is fifteen minutes before the hole exists.

## The method

1. List assets: data, money, accounts, reputation. What loss actually hurts?
2. List actors: curious user, fraudster, competitor, insider, automated bots.
3. Walk each entry point: auth, forms, uploads, APIs, webhooks, admin, third parties.
4. For each threat name impact and likelihood; fix high/high first, accept the rest in writing.
5. Check the boring classics: broken access control, injection, leaked secrets, no rate limits.
6. Revisit when scope changes; new feature, new surface.

## Rules

- You cannot protect what you have not listed.
- The attacker only needs one path; you need to close the realistic ones.
- Teach the reflex: assets, actors, entry points, ranked fixes.
