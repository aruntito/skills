---
name: auth-basics
description: "Get authentication and authorisation right without inventing your own. Use when adding login, sessions, tokens, roles, permissions or password flows to an app. Covers use a proven provider or library. Never roll your own password; authentication is who you are; hash passwords with a modern algorithm, expire sessions, rotate; Least privilege by default. For anyone doing auth basics with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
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

## Craft reflex

Hash passwords properly, short sessions, secure cookies, rate limit login, verify email, and never trust client-side identity claims.

## When to use this

Use auth-basics when adding login, sessions, tokens, roles, permissions or password flows to an app. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Get authentication and authorisation right without inventing your own.

**Why:** Auth bugs do not look like bugs. They look like someone else's account. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding login, sessions, tokens, roles, permissions or password flows to an app, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Use a proven provider or library. Never roll your own password hashing, token format or session logic. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding login, sessions, tokens, roles, permissions or password flows to an app. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** On the server, in the route handlers and middleware that check identity and permission on every request, in the session and token store, and in the login and reset flows with their rate limits and expiry. The negative tests belong there too, covering the wrong user, the expired token and the missing role, because hiding a button proves nothing.

**Why yes:** Because hiding a button is not authorisation. The server decides, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A public static page with no accounts has no auth to shorten. With real user data or any admin surface, hand-rolling password hashing, session logic or token formats to save an afternoon is dangerous rather than economical, since the failure mode is not a visible bug but someone else inside another person's account.

## Diagram

```mermaid
flowchart TD
    S0["Use a proven provider or library Never rol"] --> S1["Authentication is who you are"] --> S2["Hash passwords with a modern algorithm exp"] --> S3["Least privilege by default"] --> S4["Ratelimit login and reset flows"] --> S5["Never put secrets tokens or personal data"]
```

Read it top to bottom. Each box in auth basics must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adding login, sessions, tokens, roles, permissions or password flows to an app. A careful run:

1. Use a proven provider or library. Never roll your own password hashing, token format or session logic..
2. Authentication is who you are; authorisation is what you may do. Check both, on the server, every request..
3. Hash passwords with a modern algorithm, expire sessions, rotate tokens, revoke on logout and password change..
4. **Least privilege by default:** roles grant the minimum, admin is explicit and audited..
5. Rate-limit login and reset flows; reset links expire and work once..
6. Never put secrets, tokens or personal data in URLs, logs or client storage you do not control..

The output is the auth-basics result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: hiding a button is not authorisation. The server decides.
- Ignoring this rule: test the negative cases: wrong user, expired token, missing role.
- Ignoring this rule: teach the reflex: proven library, server checks, least privilege.

## Finish checklist

- [ ] Use a proven provider or library. Never roll your own password hashing, token format or session logic
- [ ] Authentication is who you are; authorisation is what you may do. Check both, on the server, every request
- [ ] Hash passwords with a modern algorithm, expire sessions, rotate tokens, revoke on logout and password change
- [ ] **Least privilege by default:** roles grant the minimum, admin is explicit and audited
- [ ] Rate-limit login and reset flows; reset links expire and work once
- [ ] Never put secrets, tokens or personal data in URLs, logs or client storage you do not control
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 6. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 9. Description length: 431 characters, written to trigger this skill and not its neighbours.

Plain rule for auth basics: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Get authentication and authorisation right without inventing your own.

Start here: Use a proven provider or library. Never roll your own password hashing, token format or session logic.

You need before starting: the actual auth basics request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the auth basics work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Use a proven provider or library. Never roll your own password hashing, token format or session logic | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Never put secrets, tokens or personal data in URLs, logs or client storage you do not control | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (use a proven provider or library. Never roll your own password hashing, token format or session logic.) because the output already looks finished.
- Rushing past step 2 (authentication is who you are; authorisation is what you may do. Check both, on the server, every request.) because the output already looks finished.
- Rushing past step 3 (hash passwords with a modern algorithm, expire sessions, rotate tokens, revoke on logout and password change.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For auth-basics, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (use a proven provider or library. Never roll your own password hashing, token format or session logic), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches auth basics and anyone else sees the result, no. For a private draft nobody will act on, do step one (use a proven provider or library. Never roll your own password hashing, token format or session logic) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For auth-basics, the risky gap is usually: hiding a button is not authorisation. The server decides.

**How do I know it worked?** The last step is done and evidenced: never put secrets, tokens or personal data in URLs, logs or client storage you do not control. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use auth-basics when the request sounds like: "this work comes up", "help me with auth basics", or any task where skipping use a proven provider or library. Never roll your own password hashing, token format or session logic would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For auth-basics, the evidence must cover the final step: never put secrets, tokens or personal data in URLs, logs or client storage you do not control.

## Before and after

Before: use a proven provider or library. Never roll your own password hashing, token format or session logic skipped, output looks finished, mistakes surface late.
After auth-basics: never put secrets, tokens or personal data in URLs, logs or client storage you do not control is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair auth-basics with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
