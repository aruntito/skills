---
name: test-matters
description: Write tests that catch real failures instead of chasing coverage. Use when adding tests, fixing bugs, refactoring, or deciding what an AI-generated test suite actually proves. Covers: Test behaviour users depend on; every bug fix gets the test that would have caught it, failing before; Test edges; mock boundaries, not the thing under test. Over-mocking tests the mock. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Test What Matters

A test that cannot fail proves nothing. Coverage numbers are not confidence.

## The method

1. **Test behaviour users depend on:** money paths, auth, data loss, the bug you just fixed.
2. Every bug fix gets the test that would have caught it, failing before the fix.
3. **Test edges:** empty, maximum, invalid, expired, concurrent, offline.
4. Mock boundaries, not the thing under test. Over-mocking tests the mock.
5. Fast tests run always; slow tests get quarantined with a named owner.
6. A flaky test is a bug in the suite. Fix or delete it, never retry-until-green.

## Rules

- If deleting the code keeps tests green, the tests were decoration.
- Name tests by the behaviour they protect.
- Teach the reflex: protect behaviour, prove the bug test fails first.

## When to use this

Use test-matters when when adding tests, fixing bugs, refactoring, or deciding what an AI-generated test suite actually proves. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Test behaviour users depend on"] --> S1["Every bug fix gets the test that would hav"] --> S2["Test edges"] --> S3["Mock boundaries not the thing under test O"] --> S4["Fast tests run always"] --> S5["A flaky test is a bug in the suite Fix or"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Test behaviour users depend on:** money paths, auth, data loss, the bug you just fixed.
2. Every bug fix gets the test that would have caught it, failing before the fix.
3. **Test edges:** empty, maximum, invalid, expired, concurrent, offline.
4. Mock boundaries, not the thing under test. Over-mocking tests the mock.
5. Fast tests run always; slow tests get quarantined with a named owner.
6. A flaky test is a bug in the suite. Fix or delete it, never retry-until-green.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- If deleting the code keeps tests green, the tests were decoration.
- Name tests by the behaviour they protect.
- Teach the reflex: protect behaviour, prove the bug test fails first.

## Finish checklist

- [ ] Test behaviour users depend on
- [ ] Every bug fix gets the test that would hav
- [ ] Test edges
- [ ] Mock boundaries not the thing under test O
- [ ] Fast tests run always
- [ ] A flaky test is a bug in the suite Fix or
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
