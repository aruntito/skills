---
name: auth-basics
description: Get authentication and authorisation right without inventing your own. Use when adding login, sessions, tokens, roles, permissions or password flows to an app. Covers: use a proven provider or library. Never roll your own password; authentication is who you are; hash passwords with a modern algorithm, expire sessions, rotate; Least privilege by default. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Auth Basics

Auth bugs do not look like bugs. They look like someone else's account.

## The method

1. Use a proven provider or library. Never roll your own password hashing, token format or session logic.
2. Authentication is who you are; authorisation is what you may do. Check both, on the server, every request.
3. Hash passwords with a modern algorithm, expire sessions, rotate tokens, revoke on logout and password change.
4. **Least privilege by default:** roles grant the minimum, admin is explicit and audited.
5. Rate-limit login and reset flows; reset links expire and work once.
6. Never put secrets, tokens or personal data in URLs, logs or client storage you do not control.

## Rules

- Hiding a button is not authorisation. The server decides.
- Test the negative cases: wrong user, expired token, missing role.
- Teach the reflex: proven library, server checks, least privilege.

## When to use this

Use auth-basics when when adding login, sessions, tokens, roles, permissions or password flows to an app. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Use a proven provider or library Never rol"] --> S1["Authentication is who you are"] --> S2["Hash passwords with a modern algorithm exp"] --> S3["Least privilege by default"] --> S4["Ratelimit login and reset flows"] --> S5["Never put secrets tokens or personal data"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Use a proven provider or library. Never roll your own password hashing, token format or session logic.
2. Authentication is who you are; authorisation is what you may do. Check both, on the server, every request.
3. Hash passwords with a modern algorithm, expire sessions, rotate tokens, revoke on logout and password change.
4. **Least privilege by default:** roles grant the minimum, admin is explicit and audited.
5. Rate-limit login and reset flows; reset links expire and work once.
6. Never put secrets, tokens or personal data in URLs, logs or client storage you do not control.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Hiding a button is not authorisation. The server decides.
- Test the negative cases: wrong user, expired token, missing role.
- Teach the reflex: proven library, server checks, least privilege.

## Finish checklist

- [ ] Use a proven provider or library Never rol
- [ ] Authentication is who you are
- [ ] Hash passwords with a modern algorithm exp
- [ ] Least privilege by default
- [ ] Ratelimit login and reset flows
- [ ] Never put secrets tokens or personal data
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
