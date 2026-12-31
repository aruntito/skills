---
name: handover-clean
description: "Hand work to another AI, agent or person without losing decisions, context or state. Use when switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions. Covers Decisions; State with evidence; Failed attempts; Constraints and guardrails. For anyone doing handover clean with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
---

# Handover Without Loss

Switching AI tools should not mean starting over. Most handovers lose the decisions and keep the noise.

## The mistake this prevents

A summary that says what was discussed but not what was decided, what is blocked, what was verified, and what must never be redone. The next agent re-asks settled questions, repeats failed attempts, or quietly reverses a decision.

## The handover packet

1. **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions.
2. **State with evidence:** done and verified (with proof: link, commit, screenshot, confirmation), done but unverified, in progress, blocked and on whom.
3. **Failed attempts:** what was tried, what happened, and what not to retry blindly.
4. **Constraints and guardrails:** approval gates, budgets, stop conditions, things that must not change.
5. **Source material:** the user's own words and files outrank any AI summary of them. Link originals, do not paraphrase facts that matter.
6. **Next action:** the single next step, its owner, and what approval it needs.
7. **Secrets stay out:** name where a credential lives, never its value.

## Rules

- Write for a reader with zero context and no memory of this conversation.
- Date every state claim. Stale state presented as current is how work gets duplicated.
- If something is unknown, write unknown. A named gap is useful; a guessed fill is damage.
- Teach the reflex in one line: decisions first, evidence attached, gaps named.

## Operator reflex

Hand over complete, inspectable state: what is done, pending, blocked, exact files, commands, decisions and gaps named, secrets excluded.

## When to use this

Use handover-clean when switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Hand work to another AI, agent or person without losing decisions, context or state.

**Why:** Switching AI tools should not mean starting over. Most handovers lose the decisions and keep the noise. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the handover packet the next person or agent opens cold, with dated decisions, state split into verified and unverified, links to commits, screenshots and source files, failed attempts, guardrails and the single next action with its owner. Its test is whether that reader can act without re-asking settled questions.

**Why yes:** Because write for a reader with zero context and no memory of this conversation, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A two line note is enough when the same person resumes the same small task tomorrow with full context intact. Compressing a tool switch, delegation or blocked project into a chat summary is dangerous, because proposals get upgraded to decisions, verified and guessed state blur, and failed attempts get retried blindly.

## Diagram

```mermaid
flowchart TD
    S0["Decisions"] --> S1["State with evidence"] --> S2["Failed attempts"] --> S3["Constraints and guardrails"] --> S4["Source material"] --> S5["Next action"] --> S6["Secrets stay out"]
```

Read it top to bottom. Each box in handover clean must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions. A careful run:

1. **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions..
2. **State with evidence:** done and verified (with proof: link, commit, screenshot, confirmation), done but unverified, in progress, blocked and on whom..
3. **Failed attempts:** what was tried, what happened, and what not to retry blindly..
4. **Constraints and guardrails:** approval gates, budgets, stop conditions, things that must not change..
5. **Source material:** the user's own words and files outrank any AI summary of them. Link originals, do not paraphrase facts that matter..
6. **Next action:** the single next step, its owner, and what approval it needs..
7. **Secrets stay out:** name where a credential lives, never its value..

The output is the handover-clean result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: write for a reader with zero context and no memory of this conversation.
- Ignoring this rule: date every state claim. Stale state presented as current is how work gets duplicated.
- Ignoring this rule: if something is unknown, write unknown. A named gap is useful; a guessed fill is damage.
- Ignoring this rule: teach the reflex in one line: decisions first, evidence attached, gaps named.

## Finish checklist

- [ ] **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions
- [ ] **State with evidence:** done and verified (with proof: link, commit, screenshot, confirmation), done but unverified, in progress, blocked and on whom
- [ ] **Failed attempts:** what was tried, what happened, and what not to retry blindly
- [ ] **Constraints and guardrails:** approval gates, budgets, stop conditions, things that must not change
- [ ] **Source material:** the user's own words and files outrank any AI summary of them. Link originals, do not paraphrase facts that matter
- [ ] **Next action:** the single next step, its owner, and what approval it needs
- [ ] **Secrets stay out:** name where a credential lives, never its value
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

Checklist items to pass: 10. Description length: 412 characters, written to trigger this skill and not its neighbours.

Plain rule for handover clean: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Hand work to another AI, agent or person without losing decisions, context or state.

Start here: **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions.

You need before starting: the actual handover clean request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the handover clean work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: **Secrets stay out:** name where a credential lives, never its value | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions.) because the output already looks finished.
- Rushing past step 2 (**State with evidence:** done and verified (with proof: link, commit, screenshot, confirmation), done but unverified, in progress, blocked and on whom.) because the output already looks finished.
- Rushing past step 3 (**Failed attempts:** what was tried, what happened, and what not to retry blindly.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For handover-clean, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches handover clean and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For handover-clean, the risky gap is usually: write for a reader with zero context and no memory of this conversation.

**How do I know it worked?** The last step is done and evidenced: **Secrets stay out:** name where a credential lives, never its value. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use handover-clean when the request sounds like: "a new session keeps re-asking settled questions", "help me with handover clean", or any task where skipping **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For handover-clean, the evidence must cover the final step: **Secrets stay out:** name where a credential lives, never its value.

## Before and after

Before: **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions skipped, output looks finished, mistakes surface late.
After handover-clean: **Secrets stay out:** name where a credential lives, never its value is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair handover-clean with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
