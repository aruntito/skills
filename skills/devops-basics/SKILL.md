---
name: devops-basics
description: "Run infrastructure simply and reliably. Use when setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile. Covers environments separated; deploys automated from git with rollback one step; infrastructure described in code or runbooks, never only in one head; backups automated and restore tested. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money."
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Devops Basics

Boring infrastructure is a compliment. Automate the repeatable, document the rest.

## The method

1. Environments separated: dev, staging, production with separate secrets and data.
2. Deploys automated from git with rollback one step.
3. Infrastructure described in code or runbooks, never only in one head.
4. Backups automated and restore tested.
5. Domains and SSL expiry monitored.
6. Least privilege access.
7. Production changes logged with who and why.

## Rules

- Manual production edits are incidents waiting for a witness.
- If only one person can deploy, that is the risk.
- Teach the reflex: automated deploy, tested restore, logged changes.

## When to use this

Use devops-basics when setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Run infrastructure simply and reliably.

**Why:** Boring infrastructure is a compliment. Automate the repeatable, document the rest. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Environments separated: dev, staging, production with separate secrets and data. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Wherever this work will be judged later: the repo, document, thread, dashboard or product surface named in the request, so the proof sits beside the result.

**Why yes:** Because manual production edits are incidents waiting for a witness, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Skip the full method only when the task is tiny, reversible and nobody else is affected. If money, trust, public claims or another person's time are involved, the short version is false economy.

## Diagram

```mermaid
flowchart TD
    S0["Environments separated"] --> S1["Deploys automated from git with rollback o"] --> S2["Infrastructure described in code or runboo"] --> S3["Backups automated and restore tested"] --> S4["domains and SSL expiry monitored"] --> S5["Least privilege access"] --> S6["production changes logged with who and why"]
```

Read it top to bottom. Each box in devops basics must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile. A careful run:

1. Environments separated: dev, staging, production with separate secrets and data.. Evidence noted before moving on.
2. Deploys automated from git with rollback one step.. Evidence noted before moving on.
3. Infrastructure described in code or runbooks, never only in one head.. Evidence noted before moving on.
4. Backups automated and restore tested.. Evidence noted before moving on.
5. Domains and SSL expiry monitored.. Evidence noted before moving on.
6. Least privilege access.. Evidence noted before moving on.
7. Production changes logged with who and why.. Evidence noted before moving on.

The output is the devops-basics result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: manual production edits are incidents waiting for a witness.
- Ignoring this rule: if only one person can deploy, that is the risk.
- Ignoring this rule: teach the reflex: automated deploy, tested restore, logged changes.

## Finish checklist

- [ ] Environments separated
- [ ] Deploys automated from git with rollback o
- [ ] Infrastructure described in code or runboo
- [ ] Backups automated and restore tested
- [ ] Domains and SSL expiry monitored
- [ ] Least privilege access
- [ ] Production changes logged with who and why
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 7. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 10. Description length: 541 characters, written to trigger this skill and not its neighbours.

Plain rule for devops basics: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Run infrastructure simply and reliably.

Start here: Environments separated: dev, staging, production with separate secrets and data.

You need before starting: the actual devops basics request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the devops basics work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Environments separated: dev, staging, production with separate secrets and data | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: production changes logged with who and why | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (environments separated: dev, staging, production with separate secrets and data.) because the output already looks finished.
- Rushing past step 2 (deploys automated from git with rollback one step.) because the output already looks finished.
- Rushing past step 3 (infrastructure described in code or runbooks, never only in one head.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For devops-basics, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (environments separated: dev, staging, production with separate secrets and data), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches devops basics and anyone else sees the result, no. For a private draft nobody will act on, do step one (environments separated: dev, staging, production with separate secrets and data) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For devops-basics, the risky gap is usually: manual production edits are incidents waiting for a witness.

**How do I know it worked?** The last step is done and evidenced: production changes logged with who and why. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use devops-basics when the request sounds like: "ops is manual and fragile", "help me with devops basics", or any task where skipping environments separated: dev, staging, production with separate secrets and data would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For devops-basics, the evidence must cover the final step: production changes logged with who and why.

## Before and after

Before: output looks finished, nobody can prove it, mistakes surface late.
After devops-basics: each step leaves evidence, uncertainty is named early, and the result can be checked by someone else in minutes.

## Related skills

Pair devops-basics with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
