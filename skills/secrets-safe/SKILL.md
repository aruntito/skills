---
name: secrets-safe
description: "Handle passwords, keys and tokens without leaking them. Use when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. Covers secrets live in a vault or secret manager, never in code, chat,; one secret per environment and purpose; least privilege and expiry on every key; rotate on people leaving, suspected exposure, or anything pasted. For anyone doing secrets safe with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.7.0"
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

## Security reflex

Secrets live in a vault, never in code, chat or screenshots. One secret per environment, least privilege, expiry set, rotate on any exposure.

## When to use this

Use secrets-safe when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Handle passwords, keys and tokens without leaking them.

**Why:** A leaked secret does not expire on its own. It works until someone rotates it, and attackers check first. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the vault or secret manager, CI secret settings, repo history scans, and a key inventory showing owner, environment, privilege, and expiry for each credential. Screenshots, chat, and tickets are exactly where proof of handling should never appear.

**Why yes:** Because deleting a leaked key from git history does not unleak it. Rotate, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A publishable browser key designed to be public needs scoping rather than vault ritual. For production keys, sharing the value instead of vault access, or delaying rotation after exposure, leaves a working credential in places you no longer control.

## Diagram

```mermaid
flowchart TD
    S0["Secrets live in a vault or secret manager"] --> S1["One secret per environment and purpose"] --> S2["Least privilege and expiry on every key"] --> S3["Rotate on people leaving suspected exposur"] --> S4["Scan repos and history for committed secre"] --> S5["Share access not values"]
```

Read it top to bottom. Each box in secrets safe must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. A careful run:

1. Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots..
2. One secret per environment and purpose; production keys never on laptops..
3. Least privilege and expiry on every key; unused keys get deleted..
4. Rotate on people leaving, suspected exposure, or anything pasted somewhere public..
5. Scan repos and history for committed secrets; rotation first, cleanup second..
6. Share access, not values: invite to the vault instead of sending the password..

The output is the secrets-safe result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: deleting a leaked key from git history does not unleak it. Rotate.
- Ignoring this rule: if an AI or tool asks for a raw secret in chat, refuse and use secure entry.
- Ignoring this rule: teach the reflex: vault, least privilege, rotate on exposure.

## Finish checklist

- [ ] Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots
- [ ] One secret per environment and purpose; production keys never on laptops
- [ ] Least privilege and expiry on every key; unused keys get deleted
- [ ] Rotate on people leaving, suspected exposure, or anything pasted somewhere public
- [ ] Scan repos and history for committed secrets; rotation first, cleanup second
- [ ] Share access, not values: invite to the vault instead of sending the password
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

Checklist items to pass: 9. Description length: 469 characters, written to trigger this skill and not its neighbours.

Plain rule for secrets safe: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Handle passwords, keys and tokens without leaking them.

Start here: Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots.

You need before starting: the actual secrets safe request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the secrets safe work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Secrets live in a vault or secret manager, never in code, chat, tickets or screenshots | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Share access, not values: invite to the vault instead of sending the password | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (secrets live in a vault or secret manager, never in code, chat, tickets or screenshots.) because the output already looks finished.
- Rushing past step 2 (one secret per environment and purpose; production keys never on laptops.) because the output already looks finished.
- Rushing past step 3 (least privilege and expiry on every key; unused keys get deleted.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For secrets-safe, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (secrets live in a vault or secret manager, never in code, chat, tickets or screenshots), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches secrets safe and anyone else sees the result, no. For a private draft nobody will act on, do step one (secrets live in a vault or secret manager, never in code, chat, tickets or screenshots) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For secrets-safe, the risky gap is usually: deleting a leaked key from git history does not unleak it. Rotate.

**How do I know it worked?** The last step is done and evidenced: share access, not values: invite to the vault instead of sending the password. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use secrets-safe when the request sounds like: "this work comes up", "help me with secrets safe", or any task where skipping secrets live in a vault or secret manager, never in code, chat, tickets or screenshots would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For secrets-safe, the evidence must cover the final step: share access, not values: invite to the vault instead of sending the password.

## Before and after

Before: secrets live in a vault or secret manager, never in code, chat, tickets or screenshots skipped, output looks finished, mistakes surface late.
After secrets-safe: share access, not values: invite to the vault instead of sending the password is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair secrets-safe with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
