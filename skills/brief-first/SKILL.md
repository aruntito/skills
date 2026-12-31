---
name: brief-first
description: "Turn a vague request into a clear brief before starting work, so the AI does the right task first time. Use FIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Covers Outcome; Context; Constraints; Examples. For anyone doing brief first with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.3.0"
---

# Brief Your AI

The most common beginner mistake is asking for an outcome with no context, then blaming the AI for guessing. A good brief removes the guessing.

## The mistake this prevents

"Make me a website." "Write a post." "Fix this." The AI fills every gap with an assumption: audience, tone, facts, scope, format. The result looks finished and is wrong in ways that take longer to fix than briefing properly would have taken.

## Build the brief before the work

For any non-trivial task, establish these six things first. Pull what you can from the conversation and the user's own files or prior decisions; ask only for what is genuinely missing and would change the result. Ask in one short round, not one question at a time.

1. **Outcome:** what finished looks like, and who it is for.
2. **Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier.
3. **Constraints:** budget, deadline, platform, length, language, what must not change.
4. **Examples:** one good example to match, and if possible one bad example to avoid. Examples teach faster than adjectives.
5. **Format:** structure, length and tone of the deliverable.
6. **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name.

## Rules

- Restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.
- Never invent facts to fill a gap in the brief: no made-up achievements, numbers, dates, history or credentials. Mark the gap and ask, or leave it out.
- Separate facts, assumptions, proposals and decisions in everything you produce. A beginner should always be able to see which is which.
- When the user corrects you, treat the correction as a permanent rule for the task, not a one-time fix. Restate it back so they can see it landed.
- Teach as you go, in one line: name the part of the brief that made the difference, so the user briefs better next time without a lecture.

## Always-on reflex

Before any non-trivial task, silently name outcome, audience, constraints, missing facts and approval gate. If a missing fact would change the result, ask once in one short round. If it would not, state the assumption in one line and proceed. Never fill a factual gap with invention.

## Beginner to advanced

- Beginner: outcome + context + one example.
- Intermediate: add constraints, format and approval gates.
- Advanced: add source material, prior decisions, anti-examples, success criteria and a verification step for the result.

## When to use this

Use brief-first when fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Turn a vague request into a clear brief before starting work, so the AI does the right task first time.

**Why:** The most common beginner mistake is asking for an outcome with no context, then blaming the AI for guessing. A good brief removes the guessing. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **Outcome:** what finished looks like, and who it is for. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** At the top of the chat, document or ticket where the work starts: the outcome and audience, the real facts and prior decisions, constraints, an example to match, the format, and which steps need approval before they happen. The finished deliverable is then judged against that brief, instead of against whatever each person privately assumed.

**Why yes:** Because restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** For a small reversible ask with clear context, stating your assumption in one line and proceeding is enough. On vague writing, website or document requests, or anything public, paid or irreversible, skipping the brief does not save time; the AI fills every gap with a guess, and fixing a polished but wrong result takes longer than briefing properly would have.

## Diagram

```mermaid
flowchart TD
    S0["Outcome"] --> S1["Context"] --> S2["Constraints"] --> S3["Examples"] --> S4["Format"] --> S5["Approval gates"]
```

Read it top to bottom. Each box in brief first must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. A careful run:

1. **Outcome:** what finished looks like, and who it is for..
2. **Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier..
3. **Constraints:** budget, deadline, platform, length, language, what must not change..
4. **Examples:** one good example to match, and if possible one bad example to avoid. Examples teach faster than adjectives..
5. **Format:** structure, length and tone of the deliverable..
6. **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name..

The output is the brief-first result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.
- Ignoring this rule: never invent facts to fill a gap in the brief: no made-up achievements, numbers, dates, history or credentials. Mark the gap and ask, or leave it out.
- Ignoring this rule: separate facts, assumptions, proposals and decisions in everything you produce. A beginner should always be able to see which is which.
- Ignoring this rule: when the user corrects you, treat the correction as a permanent rule for the task, not a one-time fix. Restate it back so they can see it landed.
- Ignoring this rule: teach as you go, in one line: name the part of the brief that made the difference, so the user briefs better next time without a lecture.

## Finish checklist

- [ ] **Outcome:** what finished looks like, and who it is for
- [ ] **Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier
- [ ] **Constraints:** budget, deadline, platform, length, language, what must not change
- [ ] **Examples:** one good example to match, and if possible one bad example to avoid. Examples teach faster than adjectives
- [ ] **Format:** structure, length and tone of the deliverable
- [ ] **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name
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

Checklist items to pass: 9. Description length: 530 characters, written to trigger this skill and not its neighbours.

Plain rule for brief first: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Turn a vague request into a clear brief before starting work, so the AI does the right task first time.

Start here: **Outcome:** what finished looks like, and who it is for.

You need before starting: the actual brief first request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the brief first work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Outcome:** what finished looks like, and who it is for | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Outcome:** what finished looks like, and who it is for.) because the output already looks finished.
- Rushing past step 2 (**Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier.) because the output already looks finished.
- Rushing past step 3 (**Constraints:** budget, deadline, platform, length, language, what must not change.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For brief-first, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Outcome:** what finished looks like, and who it is for), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches brief first and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Outcome:** what finished looks like, and who it is for) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For brief-first, the risky gap is usually: restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.

**How do I know it worked?** The last step is done and evidenced: **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use brief-first when the request sounds like: "a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill", "help me with brief first", or any task where skipping **Outcome:** what finished looks like, and who it is for would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For brief-first, the evidence must cover the final step: **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name.

## Before and after

Before: **Outcome:** what finished looks like, and who it is for skipped, output looks finished, mistakes surface late.
After brief-first: **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair brief-first with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
