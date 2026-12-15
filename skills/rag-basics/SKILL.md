---
name: rag-basics
description: Build retrieval-augmented generation that answers from your data honestly. Use when adding chat over documents, support bots, search answers or evaluating RAG quality. Covers: chunk by meaning, keep source metadata, test retrieval separately; retrieve more, rerank, then generate with citations to retrieved; answer only from sources; evaluate with real questions. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use rag-basics when when adding chat over documents, support bots, search answers or evaluating RAG quality. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Chunk by meaning keep source metadata test"] --> S1["Retrieve more rerank then generate with ci"] --> S2["Answer only from sources"] --> S3["Evaluate with real questions"] --> S4["Refresh index on source change"] --> S5["Log questions with no good retrieval"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Chunk by meaning, keep source metadata, test retrieval separately from answers.
2. Retrieve more, rerank, then generate with citations to retrieved passages.
3. Answer only from sources; say not found instead of inventing.
4. Evaluate with real questions: recall of right passage, answer faithfulness.
5. Refresh index on source change; stale retrieval is confident wrongness.
6. Log questions with no good retrieval; they are your content roadmap.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A bigger model cannot cite documents it never retrieved.
- No citation, no trust, especially for support and legal content.
- Teach the reflex: retrieval first, citations always, eval both.

## Finish checklist

- [ ] Chunk by meaning keep source metadata test
- [ ] Retrieve more rerank then generate with ci
- [ ] Answer only from sources
- [ ] Evaluate with real questions
- [ ] Refresh index on source change
- [ ] Log questions with no good retrieval
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
