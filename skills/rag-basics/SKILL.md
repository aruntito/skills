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
