---
name: readable-code
description: "Write code the next person can change safely. Use when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. Covers name things by what they mean in the domain, not how they are; small functions, one job each, early returns over deep nesting; delete dead code and commented-out blocks; comments explain why, never restate what the code already says. For anyone doing readable code with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
---

# Readable Code

Code is read far more than it is written. Clever is a cost, clear is a feature.

## The method

1. Name things by what they mean in the domain, not how they are implemented.
2. Small functions, one job each, early returns over deep nesting.
3. Delete dead code and commented-out blocks; version control remembers.
4. Comments explain why, never restate what the code already says.
5. Match the codebase's existing patterns before inventing new ones.
6. If a function needs a paragraph to explain, split it until it does not.

## Rules

- Working code nobody dares to touch is technical debt with interest.
- Review for readability with the same seriousness as correctness.
- Teach the reflex: names carry meaning, functions stay small.

## Craft reflex

Names say intent, functions do one thing, no clever shortcuts. Code is read far more than written, optimise for the next reader.

## When to use this

Use readable-code when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Write code the next person can change safely.

**Why:** Code is read far more than it is written. Clever is a cost, clear is a feature. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Name things by what they mean in the domain, not how they are implemented. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the pull request diff, the next bug fix, and a new teammate's first week, where domain names, small functions, and deleted dead code either explain themselves or do not. Comments should be judged there too, on whether they record why a choice was made.

**Why yes:** Because working code nobody dares to touch is technical debt with interest, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A one-off script that will be deleted tomorrow can stay rough. In shared product code, clever shorthand taxes every later reader and every AI edit, so the minutes saved writing it are repaid with interest during maintenance.

## Diagram

```mermaid
flowchart TD
    S0["Name things by what they mean in the domai"] --> S1["Small functions one job each early returns"] --> S2["Delete dead code and commentedout blocks"] --> S3["Comments explain why never restate what th"] --> S4["Match the codebases existing patterns befo"] --> S5["If a function needs a paragraph to explain"]
```

Read it top to bottom. Each box in readable code must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. A careful run:

1. Name things by what they mean in the domain, not how they are implemented..
2. Small functions, one job each, early returns over deep nesting..
3. Delete dead code and commented-out blocks; version control remembers..
4. Comments explain why, never restate what the code already says..
5. Match the codebase's existing patterns before inventing new ones..
6. If a function needs a paragraph to explain, split it until it does not..

The output is the readable-code result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: working code nobody dares to touch is technical debt with interest.
- Ignoring this rule: review for readability with the same seriousness as correctness.
- Ignoring this rule: teach the reflex: names carry meaning, functions stay small.

## Finish checklist

- [ ] Name things by what they mean in the domain, not how they are implemented
- [ ] Small functions, one job each, early returns over deep nesting
- [ ] Delete dead code and commented-out blocks; version control remembers
- [ ] Comments explain why, never restate what the code already says
- [ ] Match the codebase's existing patterns before inventing new ones
- [ ] If a function needs a paragraph to explain, split it until it does not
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

Checklist items to pass: 9. Description length: 499 characters, written to trigger this skill and not its neighbours.

Plain rule for readable code: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Write code the next person can change safely.

Start here: Name things by what they mean in the domain, not how they are implemented.

You need before starting: the actual readable code request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the readable code work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Name things by what they mean in the domain, not how they are implemented | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: If a function needs a paragraph to explain, split it until it does not | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (name things by what they mean in the domain, not how they are implemented.) because the output already looks finished.
- Rushing past step 2 (small functions, one job each, early returns over deep nesting.) because the output already looks finished.
- Rushing past step 3 (delete dead code and commented-out blocks; version control remembers.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For readable-code, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (name things by what they mean in the domain, not how they are implemented), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches readable code and anyone else sees the result, no. For a private draft nobody will act on, do step one (name things by what they mean in the domain, not how they are implemented) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For readable-code, the risky gap is usually: working code nobody dares to touch is technical debt with interest.

**How do I know it worked?** The last step is done and evidenced: if a function needs a paragraph to explain, split it until it does not. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use readable-code when the request sounds like: "AI-generated code works but nobody can maintain it", "help me with readable code", or any task where skipping name things by what they mean in the domain, not how they are implemented would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For readable-code, the evidence must cover the final step: if a function needs a paragraph to explain, split it until it does not.

## Before and after

Before: name things by what they mean in the domain, not how they are implemented skipped, output looks finished, mistakes surface late.
After readable-code: if a function needs a paragraph to explain, split it until it does not is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair readable-code with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
