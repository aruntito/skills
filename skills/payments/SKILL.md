---
name: payments
description: "Integrate payments safely and reconcile them. Use when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. Covers use hosted checkout or proven SDKs; never touch raw card data; webhooks verified by signature, idempotent, reconciled against orders; states explicit. For anyone doing payments with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
---

# Payments Integrate

Payments fail in more ways than success. Design every failure path first.

## The method

1. Use hosted checkout or proven SDKs.
2. Never touch raw card data.
3. Webhooks verified by signature, idempotent, reconciled against orders daily.
4. States explicit: pending, paid, failed, refunded, disputed.
5. Never guess from redirects.
6. Test failure modes: decline, timeout, duplicate webhook, partial refund.
7. Receipts, invoices, tax and refund policy clear before launch.

## Rules

- A success redirect is not proof of payment.
- Reconciliation catches what dashboards hide.
- Teach the reflex: webhook truth, idempotent, reconciled.

## Ops reflex

Checkout clear total before pay, webhooks verified and idempotent, refunds and failures handled, never store card data yourself.

## When to use this

Use payments when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Integrate payments safely and reconcile them.

**Why:** Payments fail in more ways than success. Design every failure path first. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Use hosted checkout or proven SDKs. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the gateway dashboard reconciled against your own orders, in webhook logs for declines and duplicates, and on the refund and dispute screens customers actually see. A successful test payment proves almost nothing; the failure paths are the surface that matters.

**Why yes:** Because a success redirect is not proof of payment, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A manual invoice for one trusted client can skip building checkout states and reconciliation jobs. The moment subscriptions, refunds, or self-serve checkout go live, guessing payment status from a redirect risks shipping unpaid orders or charging people twice.

## Diagram

```mermaid
flowchart TD
    S0["Use hosted checkout or proven SDKs"] --> S1["never touch raw card data"] --> S2["Webhooks verified by signature idempotent"] --> S3["States explicit"] --> S4["never guess from redirects"] --> S5["Test failure modes"] --> S6["Receipts invoices tax and refund policy cl"]
```

Read it top to bottom. Each box in payments must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. A careful run:

1. Use hosted checkout or proven SDKs..
2. Never touch raw card data..
3. Webhooks verified by signature, idempotent, reconciled against orders daily..
4. States explicit: pending, paid, failed, refunded, disputed..
5. Never guess from redirects..
6. Test failure modes: decline, timeout, duplicate webhook, partial refund..
7. Receipts, invoices, tax and refund policy clear before launch..

The output is the payments result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a success redirect is not proof of payment.
- Ignoring this rule: reconciliation catches what dashboards hide.
- Ignoring this rule: teach the reflex: webhook truth, idempotent, reconciled.

## Finish checklist

- [ ] Use hosted checkout or proven SDKs
- [ ] Never touch raw card data
- [ ] Webhooks verified by signature, idempotent, reconciled against orders daily
- [ ] States explicit: pending, paid, failed, refunded, disputed
- [ ] Never guess from redirects
- [ ] Test failure modes: decline, timeout, duplicate webhook, partial refund
- [ ] Receipts, invoices, tax and refund policy clear before launch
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

Checklist items to pass: 10. Description length: 367 characters, written to trigger this skill and not its neighbours.

Plain rule for payments: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Integrate payments safely and reconcile them.

Start here: Use hosted checkout or proven SDKs.

You need before starting: the actual payments request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the payments work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Use hosted checkout or proven SDKs | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Receipts, invoices, tax and refund policy clear before launch | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (use hosted checkout or proven SDKs.) because the output already looks finished.
- Rushing past step 2 (never touch raw card data.) because the output already looks finished.
- Rushing past step 3 (webhooks verified by signature, idempotent, reconciled against orders daily.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For payments, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (use hosted checkout or proven SDKs), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches payments and anyone else sees the result, no. For a private draft nobody will act on, do step one (use hosted checkout or proven SDKs) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For payments, the risky gap is usually: a success redirect is not proof of payment.

**How do I know it worked?** The last step is done and evidenced: receipts, invoices, tax and refund policy clear before launch. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use payments when the request sounds like: "this work comes up", "help me with payments", or any task where skipping use hosted checkout or proven SDKs would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For payments, the evidence must cover the final step: receipts, invoices, tax and refund policy clear before launch.

## Before and after

Before: use hosted checkout or proven SDKs skipped, output looks finished, mistakes surface late.
After payments: receipts, invoices, tax and refund policy clear before launch is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair payments with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
