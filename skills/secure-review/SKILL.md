---
name: secure-review
description: Review code for security flaws, not just correctness. Use when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Covers: trace data flow; check access control on every endpoint, including the boring read ones; look for secrets, debug endpoints, verbose errors and disabled checks; verify crypto and auth use proven libraries with safe defaults. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Secure Code Review

AI writes confident code with confident holes. Review is where they get caught.

## The method

1. Trace data flow: where does input enter, where does it land, what checks it between?
2. Check access control on every endpoint, including the boring read ones.
3. Look for secrets, debug endpoints, verbose errors and disabled checks left behind.
4. Verify crypto and auth use proven libraries with safe defaults.
5. Test negative cases in review: wrong user, tampered ID, replayed request.
6. Flag risky patterns even outside the diff; note them, do not silently expand scope.

## Rules

- Approving code you did not read is signing a blank cheque.
- The most dangerous line is the one that looks routine.
- Teach the reflex: trace data, check access, test negatives.
