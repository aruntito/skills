---
name: prompt-patterns
description: "Use proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. Covers role, task, context, constraints, format, examples; few-shot examples beat long explanations of style or format; ask for structured output when software consumes it; chain big tasks into steps with checks between, not one mega prompt. For anyone doing prompt patterns with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.9.0"
---

# Prompt Patterns

Prompting is specification writing. Patterns turn luck into repeatability.

## The method

1. Role, task, context, constraints, format, examples: the reliable skeleton.
2. Few-shot examples beat long explanations of style or format.
3. Ask for structured output when software consumes it; validate the structure.
4. Chain big tasks into steps with checks between, not one mega prompt.
5. Test prompts like code: cases, expected output, regression on change.
6. Version prompts; silent edits change behaviour invisibly.

## Rules

- A prompt that worked once in chat is not a production prompt.
- Examples are the strongest instruction you can give.
- Teach the reflex: skeleton, examples, structure, tests.

## Growth reflex

Brief first: goal, context, constraints, examples, output shape. Iterate on evidence, keep prompts reusable and versioned.

## When to use this

Use prompt-patterns when proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Use proven prompt patterns for reliable AI output.

**Why:** Prompting is specification writing. Patterns turn luck into repeatability. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Role, task, context, constraints, format, examples: the reliable skeleton. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In a test set of cases with expected output, in the structured response your software parses, and in the version history when a prompt edit changes behaviour. One good-looking answer in a chat window is not proof the pattern holds.

**Why yes:** Because a prompt that worked once in chat is not a production prompt, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A one-off brainstorm or a casual rewrite can be a loose prompt and a quick human edit. When prompts run inside a product, feed other software, or get reused by a team, skipping examples, constraints, and regression cases turns luck into silent breakage.

## Diagram

```mermaid
flowchart TD
    S0["Role task context constraints format examp"] --> S1["Fewshot examples beat long explanations of"] --> S2["Ask for structured output when software co"] --> S3["Chain big tasks into steps with checks bet"] --> S4["Test prompts like code"] --> S5["Version prompts"]
```

Read it top to bottom. Each box in prompt patterns must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. A careful run:

1. Role, task, context, constraints, format, examples: the reliable skeleton..
2. Few-shot examples beat long explanations of style or format..
3. Ask for structured output when software consumes it; validate the structure..
4. Chain big tasks into steps with checks between, not one mega prompt..
5. Test prompts like code: cases, expected output, regression on change..
6. Version prompts; silent edits change behaviour invisibly..

The output is the prompt-patterns result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a prompt that worked once in chat is not a production prompt.
- Ignoring this rule: examples are the strongest instruction you can give.
- Ignoring this rule: teach the reflex: skeleton, examples, structure, tests.

## Finish checklist

- [ ] Role, task, context, constraints, format, examples: the reliable skeleton
- [ ] Few-shot examples beat long explanations of style or format
- [ ] Ask for structured output when software consumes it; validate the structure
- [ ] Chain big tasks into steps with checks between, not one mega prompt
- [ ] Test prompts like code: cases, expected output, regression on change
- [ ] Version prompts; silent edits change behaviour invisibly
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

Checklist items to pass: 9. Description length: 474 characters, written to trigger this skill and not its neighbours.

Plain rule for prompt patterns: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Use proven prompt patterns for reliable AI output.

Start here: Role, task, context, constraints, format, examples: the reliable skeleton.

You need before starting: the actual prompt patterns request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the prompt patterns work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Role, task, context, constraints, format, examples: the reliable skeleton | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Version prompts; silent edits change behaviour invisibly | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (role, task, context, constraints, format, examples: the reliable skeleton.) because the output already looks finished.
- Rushing past step 2 (few-shot examples beat long explanations of style or format.) because the output already looks finished.
- Rushing past step 3 (ask for structured output when software consumes it; validate the structure.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For prompt-patterns, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (role, task, context, constraints, format, examples: the reliable skeleton), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches prompt patterns and anyone else sees the result, no. For a private draft nobody will act on, do step one (role, task, context, constraints, format, examples: the reliable skeleton) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For prompt-patterns, the risky gap is usually: a prompt that worked once in chat is not a production prompt.

**How do I know it worked?** The last step is done and evidenced: version prompts; silent edits change behaviour invisibly. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use prompt-patterns when the request sounds like: "prompts give inconsistent results, building AI features, or teaching a team to prompt well", "help me with prompt patterns", or any task where skipping role, task, context, constraints, format, examples: the reliable skeleton would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For prompt-patterns, the evidence must cover the final step: version prompts; silent edits change behaviour invisibly.

## Before and after

Before: role, task, context, constraints, format, examples: the reliable skeleton skipped, output looks finished, mistakes surface late.
After prompt-patterns: version prompts; silent edits change behaviour invisibly is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair prompt-patterns with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
