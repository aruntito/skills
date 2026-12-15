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
