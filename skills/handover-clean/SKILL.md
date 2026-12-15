---
name: handover-clean
description: Hand work to another AI, agent or person without losing decisions, context or state. Use when switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions. Covers: Decisions; State with evidence; Failed attempts; Constraints and guardrails. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use handover-clean when when switching tools or models, delegating to a coding agent, writing a handover or briefing document, or when a new session keeps re-asking settled questions. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Decisions"] --> S1["State with evidence"] --> S2["Failed attempts"] --> S3["Constraints and guardrails"] --> S4["Source material"] --> S5["Next action"] --> S6["Secrets stay out"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Decisions:** each settled decision in one line, with who made it and when. Mark proposals and assumptions separately; never upgrade them to decisions.
2. **State with evidence:** done and verified (with proof: link, commit, screenshot, confirmation), done but unverified, in progress, blocked and on whom.
3. **Failed attempts:** what was tried, what happened, and what not to retry blindly.
4. **Constraints and guardrails:** approval gates, budgets, stop conditions, things that must not change.
5. **Source material:** the user's own words and files outrank any AI summary of them. Link originals, do not paraphrase facts that matter.
6. **Next action:** the single next step, its owner, and what approval it needs.
7. **Secrets stay out:** name where a credential lives, never its value.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Write for a reader with zero context and no memory of this conversation.
- Date every state claim. Stale state presented as current is how work gets duplicated.
- If something is unknown, write unknown. A named gap is useful; a guessed fill is damage.
- Teach the reflex in one line: decisions first, evidence attached, gaps named.

## Finish checklist

- [ ] Decisions
- [ ] State with evidence
- [ ] Failed attempts
- [ ] Constraints and guardrails
- [ ] Source material
- [ ] Next action
- [ ] Secrets stay out
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
