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

## When to use this

Use secure-review when when reviewing pull requests, AI-generated code, auth or payment changes, or before release. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Trace data flow"] --> S1["Check access control on every endpoint inc"] --> S2["Look for secrets debug endpoints verbose e"] --> S3["Verify crypto and auth use proven librarie"] --> S4["Test negative cases in review"] --> S5["Flag risky patterns even outside the diff"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Trace data flow: where does input enter, where does it land, what checks it between?
2. Check access control on every endpoint, including the boring read ones.
3. Look for secrets, debug endpoints, verbose errors and disabled checks left behind.
4. Verify crypto and auth use proven libraries with safe defaults.
5. Test negative cases in review: wrong user, tampered ID, replayed request.
6. Flag risky patterns even outside the diff; note them, do not silently expand scope.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Approving code you did not read is signing a blank cheque.
- The most dangerous line is the one that looks routine.
- Teach the reflex: trace data, check access, test negatives.

## Finish checklist

- [ ] Trace data flow
- [ ] Check access control on every endpoint inc
- [ ] Look for secrets debug endpoints verbose e
- [ ] Verify crypto and auth use proven librarie
- [ ] Test negative cases in review
- [ ] Flag risky patterns even outside the diff
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
