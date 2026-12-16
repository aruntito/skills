---
name: safe-migrations
description: "Run database and data migrations without downtime or loss. Use when changing schemas, moving data, backfilling or migrating platforms. Covers backup and proven restore before touching production data; expand then contract; reversible steps with rollback tested on staging copy; locking and long transactions measured on realistic data volume. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money."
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
6. Monitor errors through the window.

## Rules

- Never migrate and deploy breaking code in one step.
- Friday night is not migration time.
- Teach the reflex: backup, expand-contract, verify counts.

## When to use this

Use safe-migrations when changing schemas, moving data, backfilling or migrating platforms. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Run database and data migrations without downtime or loss.

**Why:** Migrations touch the one thing you cannot recreate: user data. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when changing schemas, moving data, backfilling or migrating platforms, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Backup and proven restore before touching production data. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when changing schemas, moving data, backfilling or migrating platforms. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Wherever this work will be judged later: the repo, document, thread, dashboard or product surface named in the request, so the proof sits beside the result.

**Why yes:** Because never migrate and deploy breaking code in one step, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Skip the full method only when the task is tiny, reversible and nobody else is affected. If money, trust, public claims or another person's time are involved, the short version is false economy.

## Diagram

```mermaid
flowchart TD
    S0["Backup and proven restore before touching"] --> S1["Expand then contract"] --> S2["Reversible steps with rollback tested on s"] --> S3["Locking and long transactions measured on"] --> S4["Verify counts and checksums after"] --> S5["monitor errors through the window"]
```

Read it top to bottom. Each box in safe migrations must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are changing schemas, moving data, backfilling or migrating platforms. A careful run:

1. Backup and proven restore before touching production data.. Evidence noted before moving on.
2. Expand then contract: add new, dual-write, backfill batched, then remove old.. Evidence noted before moving on.
3. Reversible steps with rollback tested on staging copy.. Evidence noted before moving on.
4. Locking and long transactions measured on realistic data volume.. Evidence noted before moving on.
5. Verify counts and checksums after.. Evidence noted before moving on.
6. Monitor errors through the window.. Evidence noted before moving on.

The output is the safe-migrations result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: never migrate and deploy breaking code in one step.
- Ignoring this rule: friday night is not migration time.
- Ignoring this rule: teach the reflex: backup, expand-contract, verify counts.

## Finish checklist

- [ ] Backup and proven restore before touching
- [ ] Expand then contract
- [ ] Reversible steps with rollback tested on s
- [ ] Locking and long transactions measured on
- [ ] Verify counts and checksums after
- [ ] Monitor errors through the window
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

Checklist items to pass: 9. Description length: 554 characters, written to trigger this skill and not its neighbours.

Plain rule for safe migrations: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Run database and data migrations without downtime or loss.

Start here: Backup and proven restore before touching production data.

You need before starting: the actual safe migrations request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the safe migrations work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Backup and proven restore before touching production data | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: monitor errors through the window | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (backup and proven restore before touching production data.) because the output already looks finished.
- Rushing past step 2 (expand then contract: add new, dual-write, backfill batched, then remove old.) because the output already looks finished.
- Rushing past step 3 (reversible steps with rollback tested on staging copy.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For safe-migrations, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (backup and proven restore before touching production data), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches safe migrations and anyone else sees the result, no. For a private draft nobody will act on, do step one (backup and proven restore before touching production data) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For safe-migrations, the risky gap is usually: never migrate and deploy breaking code in one step.

**How do I know it worked?** The last step is done and evidenced: monitor errors through the window. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use safe-migrations when the request sounds like: "this work comes up", "help me with safe migrations", or any task where skipping backup and proven restore before touching production data would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For safe-migrations, the evidence must cover the final step: monitor errors through the window.

## Before and after

Before: output looks finished, nobody can prove it, mistakes surface late.
After safe-migrations: each step leaves evidence, uncertainty is named early, and the result can be checked by someone else in minutes.

## Related skills

Pair safe-migrations with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
