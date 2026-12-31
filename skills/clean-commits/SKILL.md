---
name: clean-commits
description: "Make git history readable and safe to review. Use when committing, branching, opening pull requests, or untangling messy history before merge. Covers one logical change per commit; never commit secrets, generated junk or unrelated formatting sweeps; branch names say the work; review your own diff before asking anyone else to. For anyone doing clean commits with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
---

# Clean Commits

History is documentation that cannot drift from the code. Messy history is a tax on every future reader.

## The method

1. One logical change per commit; the message says why, not just what.
2. Never commit secrets, generated junk or unrelated formatting sweeps.
3. Branch names say the work; pull requests explain context, evidence and risk.
4. Review your own diff before asking anyone else to.
5. Force-push only your own unshared branches, never shared history.
6. Merged is not deployed; say which state you actually verified.

## Rules

- If a commit message needs 'and', it is probably two commits.
- Small diffs get real reviews; giant diffs get rubber stamps.
- Teach the reflex: one change, clear why, self-reviewed diff.

## Craft reflex

One logical change per commit, message says why, diff reviewed before push, no secrets, no unrelated files riding along.

## When to use this

Use clean-commits when committing, branching, opening pull requests, or untangling messy history before merge. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Make git history readable and safe to review.

**Why:** History is documentation that cannot drift from the code. Messy history is a tax on every future reader. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when committing, branching, opening pull requests, or untangling messy history before merge, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: One logical change per commit; the message says why, not just what. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when committing, branching, opening pull requests, or untangling messy history before merge. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the git history and the diff a reviewer opens: one logical change per commit, a message that says why, branch names that name the work, and a pull request explaining context, evidence and risk. Later, during a bisect or a blame, that history is the documentation that cannot drift from the code.

**Why yes:** Because if a commit message needs 'and', it is probably two commits, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A local scratch commit you will squash before sharing can be as rough as you like. Once history is shared, giant mixed diffs, unrelated formatting sweeps or a committed secret tax every future reader, get rubber-stamped instead of reviewed, and force-pushing over shared work can erase someone else's day.

## Diagram

```mermaid
flowchart TD
    S0["One logical change per commit"] --> S1["Never commit secrets generated junk or unr"] --> S2["Branch names say the work"] --> S3["Review your own diff before asking anyone"] --> S4["Forcepush only your own unshared branches"] --> S5["Merged is not deployed"]
```

Read it top to bottom. Each box in clean commits must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are committing, branching, opening pull requests, or untangling messy history before merge. A careful run:

1. One logical change per commit; the message says why, not just what..
2. Never commit secrets, generated junk or unrelated formatting sweeps..
3. Branch names say the work; pull requests explain context, evidence and risk..
4. Review your own diff before asking anyone else to..
5. Force-push only your own unshared branches, never shared history..
6. Merged is not deployed; say which state you actually verified..

The output is the clean-commits result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: if a commit message needs 'and', it is probably two commits.
- Ignoring this rule: small diffs get real reviews; giant diffs get rubber stamps.
- Ignoring this rule: teach the reflex: one change, clear why, self-reviewed diff.

## Finish checklist

- [ ] One logical change per commit; the message says why, not just what
- [ ] Never commit secrets, generated junk or unrelated formatting sweeps
- [ ] Branch names say the work; pull requests explain context, evidence and risk
- [ ] Review your own diff before asking anyone else to
- [ ] Force-push only your own unshared branches, never shared history
- [ ] Merged is not deployed; say which state you actually verified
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

Checklist items to pass: 9. Description length: 406 characters, written to trigger this skill and not its neighbours.

Plain rule for clean commits: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Make git history readable and safe to review.

Start here: One logical change per commit; the message says why, not just what.

You need before starting: the actual clean commits request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the clean commits work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: One logical change per commit; the message says why, not just what | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Merged is not deployed; say which state you actually verified | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (one logical change per commit; the message says why, not just what.) because the output already looks finished.
- Rushing past step 2 (never commit secrets, generated junk or unrelated formatting sweeps.) because the output already looks finished.
- Rushing past step 3 (branch names say the work; pull requests explain context, evidence and risk.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For clean-commits, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (one logical change per commit; the message says why, not just what), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches clean commits and anyone else sees the result, no. For a private draft nobody will act on, do step one (one logical change per commit; the message says why, not just what) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For clean-commits, the risky gap is usually: if a commit message needs 'and', it is probably two commits.

**How do I know it worked?** The last step is done and evidenced: merged is not deployed; say which state you actually verified. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use clean-commits when the request sounds like: "this work comes up", "help me with clean commits", or any task where skipping one logical change per commit; the message says why, not just what would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For clean-commits, the evidence must cover the final step: merged is not deployed; say which state you actually verified.

## Before and after

Before: one logical change per commit; the message says why, not just what skipped, output looks finished, mistakes surface late.
After clean-commits: merged is not deployed; say which state you actually verified is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair clean-commits with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
