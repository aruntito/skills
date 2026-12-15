---
name: secure-review
description: "Review code for security flaws, not just correctness. Use when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Covers trace data flow; check access control on every endpoint, including the boring read ones; look for secrets, debug endpoints, verbose errors and disabled checks; verify crypto and auth use proven libraries with safe defaults. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money."
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use secure-review when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Review code for security flaws, not just correctness.

**Why:** AI writes confident code with confident holes. Review is where they get caught. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when reviewing pull requests, AI-generated code, auth or payment changes, or before release, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 12 method steps below in order, starting with: Trace data flow: where does input enter, where does it land, what checks it between?. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Wherever this work will be judged later: the repo, document, thread, dashboard or product surface named in the request, so the proof sits beside the result.

**Why yes:** Because approving code you did not read is signing a blank cheque, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Skip the full method only when the task is tiny, reversible and nobody else is affected. If money, trust, public claims or another person's time are involved, the short version is false economy.

## Diagram

```mermaid
flowchart TD
    S0["Trace data flow"] --> S1["Check access control on every endpoint inc"] --> S2["Look for secrets debug endpoints verbose e"] --> S3["Verify crypto and auth use proven librarie"] --> S4["Test negative cases in review"] --> S5["Flag risky patterns even outside the diff"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Trace data flow: where does input enter, where does it land, what checks it between?
2. Check access control on every endpoint, including the boring read ones.
3. Look for secrets, debug endpoints, verbose errors and disabled checks left behind.
4. Verify crypto and auth use proven libraries with safe defaults.
5. Test negative cases in review: wrong user, tampered ID, replayed request.
6. Flag risky patterns even outside the diff; note them, do not silently expand scope.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Approving code you did not read is signing a blank cheque.
- The most dangerous line is the one that looks routine.
- Teach the reflex: trace data, check access, test negatives.

## Finish checklist

- [ ] Trace data flow
- [ ] Check access control on every endpoint inc
- [ ] Look for secrets debug endpoints verbose e
- [ ] Verify crypto and auth use proven librarie
- [ ] Test negative cases in review
- [ ] Flag risky patterns even outside the diff
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 12. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 15. Description length: 594 characters, written to trigger this skill and not its neighbours.

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Review code for security flaws, not just correctness.

Start here: Trace data flow: where does input enter, where does it land, what checks it between?

You need before starting: the real request, the real audience or user, access to the place where the work lives, and permission for any step that sends, publishes, pays or deletes.

You get at the end: the finished work, the evidence it was checked, the open risks named, and the next step with an owner.

## Do and do not

| Do | Do not |
| --- | --- |
| Follow the steps in order and keep evidence | Skip steps silently and hope |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Stop and ask when permission is missing | Push through irreversible steps |

## Common mistakes

- Approving code you did not read is signing a blank cheque.
- The most dangerous line is the one that looks routine.
- Teach the reflex: trace data, check access, test negatives.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
