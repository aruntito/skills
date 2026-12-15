---
name: api-contracts
description: Design and change APIs without breaking consumers. Use when creating endpoints, changing request or response shapes, versioning, or integrating a third-party API. Covers: Define the contract first; Errors are part of the contract; additive changes are safe; validate at the boundary, trust nothing from the client, return the. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Api Contracts

An API is a promise. Breaking it silently breaks every consumer at once.

## The method

1. **Define the contract first:** inputs, outputs, errors, status codes, examples for each.
2. **Errors are part of the contract:** stable codes, plain messages, no stack traces to clients.
3. Additive changes are safe; renames, removals and type changes are breaking. Version them.
4. Validate at the boundary, trust nothing from the client, return the exact field that failed.
5. Paginate lists, cap payloads, and make writes idempotent where retries happen.
6. Document with real examples and test the contract, not just the handler.

## Rules

- Never change a shipped field's meaning to fix a bug; add the new field.
- If consumers exist, the changelog entry is part of the change.
- Teach the reflex: contract first, code second, breaking changes versioned.
