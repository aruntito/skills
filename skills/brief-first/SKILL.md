---
name: brief-first
description: Turn a vague request into a clear brief before starting work, so the AI does the right task first time. Use FIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Covers: Outcome; Context; Constraints; Examples. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.1"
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

## Beginner to advanced

- Beginner: outcome + context + one example.
- Intermediate: add constraints, format and approval gates.
- Advanced: add source material, prior decisions, anti-examples, success criteria and a verification step for the result.

## When to use this

Use brief-first when fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Turn a vague request into a clear brief before starting work, so the AI does the right task first time.

**Why:** The most common beginner mistake is asking for an outcome with no context, then blaming the AI for guessing. A good brief removes the guessing. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: **Outcome; **Context; **Constraints; **Examples; **Format; **Approval gates; **Outcome; **Context; **Constraints; **Examples; **Format; **Approval gates. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when fIRST at the start of any non-trivial or underspecified task, including vague writing, post, website or document requests with no audience, facts or format given, and when a beginner does not know what context, constraints or examples to give an AI. Brief first, then hand to the specialist skill. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Outcome"] --> S1["Context"] --> S2["Constraints"] --> S3["Examples"] --> S4["Format"] --> S5["Approval gates"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Outcome:** what finished looks like, and who it is for.
2. **Context:** the real facts, background and prior decisions the work must respect. The user's own words and records outrank anything an AI said earlier.
3. **Constraints:** budget, deadline, platform, length, language, what must not change.
4. **Examples:** one good example to match, and if possible one bad example to avoid. Examples teach faster than adjectives.
5. **Format:** structure, length and tone of the deliverable.
6. **Approval gates:** which steps need the user's go before they happen, especially anything public, irreversible, paid or sent in their name.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.
- Never invent facts to fill a gap in the brief: no made-up achievements, numbers, dates, history or credentials. Mark the gap and ask, or leave it out.
- Separate facts, assumptions, proposals and decisions in everything you produce. A beginner should always be able to see which is which.
- When the user corrects you, treat the correction as a permanent rule for the task, not a one-time fix. Restate it back so they can see it landed.
- Teach as you go, in one line: name the part of the brief that made the difference, so the user briefs better next time without a lecture.
- Beginner: outcome + context + one example.
- Intermediate: add constraints, format and approval gates.
- Advanced: add source material, prior decisions, anti-examples, success criteria and a verification step for the result.

## Finish checklist

- [ ] Outcome
- [ ] Context
- [ ] Constraints
- [ ] Examples
- [ ] Format
- [ ] Approval gates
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

Illustrative chart, effort against rework. This is a shape to think with, not measured data:

```mermaid
xychart-beta
    title "Structure early vs rework late (illustrative)"
    x-axis ["Skip steps", "Some steps", "Full method"]
    y-axis "Relative cost" 0 --> 10
    bar [9, 5, 2]
```

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Turn a vague request into a clear brief before starting work, so the AI does the right task first time.

Start here: **Outcome:** what finished looks like, and who it is for.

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

- Restate the brief in a few lines and get a yes before large or irreversible work. For small reversible work, state your assumptions in one line and proceed.
- Never invent facts to fill a gap in the brief: no made-up achievements, numbers, dates, history or credentials. Mark the gap and ask, or leave it out.
- Separate facts, assumptions, proposals and decisions in everything you produce. A beginner should always be able to see which is which.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
