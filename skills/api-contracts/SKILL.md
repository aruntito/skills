---
name: api-contracts
description: "Design and change APIs without breaking consumers. Use when creating endpoints, changing request or response shapes, versioning, or integrating a third-party API. Covers Define the contract first; Errors are part of the contract; additive changes are safe; validate at the boundary, trust nothing from the client, return the. For anyone doing api contracts with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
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

## Craft reflex

Contract first: request, response, errors, auth, pagination and versioning written before code. Breaking changes get a new version, never silent drift.

## When to use this

Use api-contracts when creating endpoints, changing request or response shapes, versioning, or integrating a third-party API. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Design and change APIs without breaking consumers.

**Why:** An API is a promise. Breaking it silently breaks every consumer at once. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when creating endpoints, changing request or response shapes, versioning, or integrating a third-party API, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **Define the contract first:** inputs, outputs, errors, status codes, examples for each. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when creating endpoints, changing request or response shapes, versioning, or integrating a third-party API. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the contract itself, whether that is an OpenAPI spec or a written schema with examples, in the contract tests running in CI, and in the changelog consumers read before they upgrade. Real error responses from the live endpoint are part of the evidence too, since stable codes and plain messages are what client code actually depends on.

**Why yes:** Because never change a shipped field's meaning to fix a bug; add the new field, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A private endpoint inside a throwaway script, with no other consumers, can be shaped as you go. Once another team, app or customer builds on it, skipping versioning or silently renaming a field breaks every consumer at once, and the fix costs far more than writing the contract first would have.

## Diagram

```mermaid
flowchart TD
    S0["Define the contract first"] --> S1["Errors are part of the contract"] --> S2["Additive changes are safe"] --> S3["Validate at the boundary trust nothing fro"] --> S4["Paginate lists cap payloads and make write"] --> S5["Document with real examples and test the c"]
```

Read it top to bottom. Each box in api contracts must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are creating endpoints, changing request or response shapes, versioning, or integrating a third-party API. A careful run:

1. **Define the contract first:** inputs, outputs, errors, status codes, examples for each..
2. **Errors are part of the contract:** stable codes, plain messages, no stack traces to clients..
3. Additive changes are safe; renames, removals and type changes are breaking. Version them..
4. Validate at the boundary, trust nothing from the client, return the exact field that failed..
5. Paginate lists, cap payloads, and make writes idempotent where retries happen..
6. Document with real examples and test the contract, not just the handler..

The output is the api-contracts result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: never change a shipped field's meaning to fix a bug; add the new field.
- Ignoring this rule: if consumers exist, the changelog entry is part of the change.
- Ignoring this rule: teach the reflex: contract first, code second, breaking changes versioned.

## Finish checklist

- [ ] **Define the contract first:** inputs, outputs, errors, status codes, examples for each
- [ ] **Errors are part of the contract:** stable codes, plain messages, no stack traces to clients
- [ ] Additive changes are safe; renames, removals and type changes are breaking. Version them
- [ ] Validate at the boundary, trust nothing from the client, return the exact field that failed
- [ ] Paginate lists, cap payloads, and make writes idempotent where retries happen
- [ ] Document with real examples and test the contract, not just the handler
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

Checklist items to pass: 9. Description length: 404 characters, written to trigger this skill and not its neighbours.

Plain rule for api contracts: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Design and change APIs without breaking consumers.

Start here: **Define the contract first:** inputs, outputs, errors, status codes, examples for each.

You need before starting: the actual api contracts request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the api contracts work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Define the contract first:** inputs, outputs, errors, status codes, examples for each | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Document with real examples and test the contract, not just the handler | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Define the contract first:** inputs, outputs, errors, status codes, examples for each.) because the output already looks finished.
- Rushing past step 2 (**Errors are part of the contract:** stable codes, plain messages, no stack traces to clients.) because the output already looks finished.
- Rushing past step 3 (additive changes are safe; renames, removals and type changes are breaking. Version them.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For api-contracts, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Define the contract first:** inputs, outputs, errors, status codes, examples for each), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches api contracts and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Define the contract first:** inputs, outputs, errors, status codes, examples for each) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For api-contracts, the risky gap is usually: never change a shipped field's meaning to fix a bug; add the new field.

**How do I know it worked?** The last step is done and evidenced: document with real examples and test the contract, not just the handler. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use api-contracts when the request sounds like: "this work comes up", "help me with api contracts", or any task where skipping **Define the contract first:** inputs, outputs, errors, status codes, examples for each would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For api-contracts, the evidence must cover the final step: document with real examples and test the contract, not just the handler.

## Before and after

Before: **Define the contract first:** inputs, outputs, errors, status codes, examples for each skipped, output looks finished, mistakes surface late.
After api-contracts: document with real examples and test the contract, not just the handler is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair api-contracts with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
