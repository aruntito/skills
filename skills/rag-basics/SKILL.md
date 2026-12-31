---
name: rag-basics
description: "Build retrieval-augmented generation that answers from your data honestly. Use when adding chat over documents, support bots, search answers or evaluating RAG quality. Covers chunk by meaning, keep source metadata, test retrieval separately; retrieve more, rerank, then generate with citations to retrieved; answer only from sources; evaluate with real questions. For anyone doing rag basics with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.9.0"
---

# Rag Basics

RAG fails at retrieval long before generation. Fix the evidence pipeline first.

## The method

1. Chunk by meaning, keep source metadata, test retrieval separately from answers.
2. Retrieve more, rerank, then generate with citations to retrieved passages.
3. Answer only from sources; say not found instead of inventing.
4. Evaluate with real questions: recall of right passage, answer faithfulness.
5. Refresh index on source change; stale retrieval is confident wrongness.
6. Log questions with no good retrieval; they are your content roadmap.

## Rules

- A bigger model cannot cite documents it never retrieved.
- No citation, no trust, especially for support and legal content.
- Teach the reflex: retrieval first, citations always, eval both.

## Growth reflex

Retrieve from trusted sources, cite chunks, say unknown when retrieval is weak. Evaluate answers against source, never hallucinate citations.

## When to use this

Use rag-basics when adding chat over documents, support bots, search answers or evaluating RAG quality. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build retrieval-augmented generation that answers from your data honestly.

**Why:** RAG fails at retrieval long before generation. Fix the evidence pipeline first. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding chat over documents, support bots, search answers or evaluating RAG quality, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Chunk by meaning, keep source metadata, test retrieval separately from answers. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding chat over documents, support bots, search answers or evaluating RAG quality. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the support bot transcript, the help centre search results, and the evaluation set, where every answer can be opened back to the passage it cites. Keep retrieval logs and unanswered questions beside the index so stale chunks and missing content stay visible.

**Why yes:** Because a bigger model cannot cite documents it never retrieved, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A throwaway prototype over a handful of public documents can use a simple pipeline and manual spot checks. Once customers or staff rely on the answers, skipping retrieval tests and citations turns fluent invention into a support and legal risk.

## Diagram

```mermaid
flowchart TD
    S0["Chunk by meaning keep source metadata test"] --> S1["Retrieve more rerank then generate with ci"] --> S2["Answer only from sources"] --> S3["Evaluate with real questions"] --> S4["Refresh index on source change"] --> S5["Log questions with no good retrieval"]
```

Read it top to bottom. Each box in rag basics must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adding chat over documents, support bots, search answers or evaluating RAG quality. A careful run:

1. Chunk by meaning, keep source metadata, test retrieval separately from answers..
2. Retrieve more, rerank, then generate with citations to retrieved passages..
3. Answer only from sources; say not found instead of inventing..
4. Evaluate with real questions: recall of right passage, answer faithfulness..
5. Refresh index on source change; stale retrieval is confident wrongness..
6. Log questions with no good retrieval; they are your content roadmap..

The output is the rag-basics result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a bigger model cannot cite documents it never retrieved.
- Ignoring this rule: no citation, no trust, especially for support and legal content.
- Ignoring this rule: teach the reflex: retrieval first, citations always, eval both.

## Finish checklist

- [ ] Chunk by meaning, keep source metadata, test retrieval separately from answers
- [ ] Retrieve more, rerank, then generate with citations to retrieved passages
- [ ] Answer only from sources; say not found instead of inventing
- [ ] Evaluate with real questions: recall of right passage, answer faithfulness
- [ ] Refresh index on source change; stale retrieval is confident wrongness
- [ ] Log questions with no good retrieval; they are your content roadmap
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

Checklist items to pass: 9. Description length: 439 characters, written to trigger this skill and not its neighbours.

Plain rule for rag basics: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build retrieval-augmented generation that answers from your data honestly.

Start here: Chunk by meaning, keep source metadata, test retrieval separately from answers.

You need before starting: the actual rag basics request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the rag basics work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Chunk by meaning, keep source metadata, test retrieval separately from answers | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Log questions with no good retrieval; they are your content roadmap | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (chunk by meaning, keep source metadata, test retrieval separately from answers.) because the output already looks finished.
- Rushing past step 2 (retrieve more, rerank, then generate with citations to retrieved passages.) because the output already looks finished.
- Rushing past step 3 (answer only from sources; say not found instead of inventing.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For rag-basics, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (chunk by meaning, keep source metadata, test retrieval separately from answers), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches rag basics and anyone else sees the result, no. For a private draft nobody will act on, do step one (chunk by meaning, keep source metadata, test retrieval separately from answers) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For rag-basics, the risky gap is usually: a bigger model cannot cite documents it never retrieved.

**How do I know it worked?** The last step is done and evidenced: log questions with no good retrieval; they are your content roadmap. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use rag-basics when the request sounds like: "this work comes up", "help me with rag basics", or any task where skipping chunk by meaning, keep source metadata, test retrieval separately from answers would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For rag-basics, the evidence must cover the final step: log questions with no good retrieval; they are your content roadmap.

## Before and after

Before: chunk by meaning, keep source metadata, test retrieval separately from answers skipped, output looks finished, mistakes surface late.
After rag-basics: log questions with no good retrieval; they are your content roadmap is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair rag-basics with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
