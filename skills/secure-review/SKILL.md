---
name: secure-review
description: "Review code for security flaws, not just correctness. Use when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Covers trace data flow; check access control on every endpoint, including the boring read ones; look for secrets, debug endpoints, verbose errors and disabled checks; verify crypto and auth use proven libraries with safe defaults. For anyone doing secure review with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.7.0"
---

# Secure Code Review

AI writes confident code with confident holes. Review is where they get caught.

## The method

1. Trace data flow: where does input enter, where does it land, what checks it between?
2. Check access control on every endpoint, including the boring read ones.
3. Look for secrets, debug endpoints, verbose errors and disabled checks left behind.
4. Verify crypto and auth use proven libraries with safe defaults.
5. Test negative cases in review: wrong user, tampered ID, replayed request.
6. Flag risky patterns even outside the diff; note them, do not silently expand scope.

## Rules

- Approving code you did not read is signing a blank cheque.
- The most dangerous line is the one that looks routine.
- Teach the reflex: trace data, check access, test negatives.

## Security reflex

Trace the data flow and check access control on every endpoint, including boring reads. Hunt secrets, debug paths and disabled checks, test the negatives.

## When to use this

Use secure-review when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Review code for security flaws, not just correctness.

**Why:** AI writes confident code with confident holes. Review is where they get caught. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when reviewing pull requests, AI-generated code, auth or payment changes, or before release, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Trace data flow: where does input enter, where does it land, what checks it between?. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the pull request diff traced from input entry to where data lands, in access checks on every endpoint including plain reads, and in negative tests using the wrong user, a tampered ID, and a replayed request. Risky patterns outside the diff get flagged there too.

**Why yes:** Because approving code you did not read is signing a blank cheque, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A documentation typo or isolated styling change needs no deep security pass. For auth, payments, or AI-generated endpoints, skimming the happy path is how confident code ships with confident holes.

## Diagram

```mermaid
flowchart TD
    S0["Trace data flow"] --> S1["Check access control on every endpoint inc"] --> S2["Look for secrets debug endpoints verbose e"] --> S3["Verify crypto and auth use proven librarie"] --> S4["Test negative cases in review"] --> S5["Flag risky patterns even outside the diff"]
```

Read it top to bottom. Each box in secure review must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are reviewing pull requests, AI-generated code, auth or payment changes, or before release. A careful run:

1. Trace data flow: where does input enter, where does it land, what checks it between?.
2. Check access control on every endpoint, including the boring read ones..
3. Look for secrets, debug endpoints, verbose errors and disabled checks left behind..
4. Verify crypto and auth use proven libraries with safe defaults..
5. Test negative cases in review: wrong user, tampered ID, replayed request..
6. Flag risky patterns even outside the diff; note them, do not silently expand scope..

The output is the secure-review result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: approving code you did not read is signing a blank cheque.
- Ignoring this rule: the most dangerous line is the one that looks routine.
- Ignoring this rule: teach the reflex: trace data, check access, test negatives.

## Finish checklist

- [ ] Trace data flow: where does input enter, where does it land, what checks it between?
- [ ] Check access control on every endpoint, including the boring read ones
- [ ] Look for secrets, debug endpoints, verbose errors and disabled checks left behind
- [ ] Verify crypto and auth use proven libraries with safe defaults
- [ ] Test negative cases in review: wrong user, tampered ID, replayed request
- [ ] Flag risky patterns even outside the diff; note them, do not silently expand scope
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

Checklist items to pass: 9. Description length: 460 characters, written to trigger this skill and not its neighbours.

Plain rule for secure review: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Review code for security flaws, not just correctness.

Start here: Trace data flow: where does input enter, where does it land, what checks it between?

You need before starting: the actual secure review request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the secure review work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Trace data flow: where does input enter, where does it land, what checks it between? | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Flag risky patterns even outside the diff; note them, do not silently expand scope | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (trace data flow: where does input enter, where does it land, what checks it between?) because the output already looks finished.
- Rushing past step 2 (check access control on every endpoint, including the boring read ones.) because the output already looks finished.
- Rushing past step 3 (look for secrets, debug endpoints, verbose errors and disabled checks left behind.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For secure-review, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (trace data flow: where does input enter, where does it land, what checks it between?), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches secure review and anyone else sees the result, no. For a private draft nobody will act on, do step one (trace data flow: where does input enter, where does it land, what checks it between?) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For secure-review, the risky gap is usually: approving code you did not read is signing a blank cheque.

**How do I know it worked?** The last step is done and evidenced: flag risky patterns even outside the diff; note them, do not silently expand scope. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use secure-review when the request sounds like: "this work comes up", "help me with secure review", or any task where skipping trace data flow: where does input enter, where does it land, what checks it between? would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For secure-review, the evidence must cover the final step: flag risky patterns even outside the diff; note them, do not silently expand scope.

## Before and after

Before: trace data flow: where does input enter, where does it land, what checks it between? skipped, output looks finished, mistakes surface late.
After secure-review: flag risky patterns even outside the diff; note them, do not silently expand scope is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair secure-review with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
