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

## When to use this

Use threat-model when when designing anything with users, money, data or public exposure, or reviewing where an attacker would actually go. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["List assets"] --> S1["List actors"] --> S2["Walk each entry point"] --> S3["For each threat name impact and likelihood"] --> S4["Check the boring classics"] --> S5["Revisit when scope changes"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. List assets: data, money, accounts, reputation. What loss actually hurts?
2. List actors: curious user, fraudster, competitor, insider, automated bots.
3. Walk each entry point: auth, forms, uploads, APIs, webhooks, admin, third parties.
4. For each threat name impact and likelihood; fix high/high first, accept the rest in writing.
5. Check the boring classics: broken access control, injection, leaked secrets, no rate limits.
6. Revisit when scope changes; new feature, new surface.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- You cannot protect what you have not listed.
- The attacker only needs one path; you need to close the realistic ones.
- Teach the reflex: assets, actors, entry points, ranked fixes.

## Finish checklist

- [ ] List assets
- [ ] List actors
- [ ] Walk each entry point
- [ ] For each threat name impact and likelihood
- [ ] Check the boring classics
- [ ] Revisit when scope changes
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
