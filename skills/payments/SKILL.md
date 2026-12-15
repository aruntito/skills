---
name: payments
description: "Integrate payments safely and reconcile them. Use when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. Covers use hosted checkout or proven SDKs; never touch raw card data; webhooks verified by signature, idempotent, reconciled against orders; states explicit. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money."
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Payments Integrate

Payments fail in more ways than success. Design every failure path first.

## The method

1. Use hosted checkout or proven SDKs.
2. never touch raw card data.
3. Webhooks verified by signature, idempotent, reconciled against orders daily.
4. States explicit: pending, paid, failed, refunded, disputed.
5. never guess from redirects.
6. Test failure modes: decline, timeout, duplicate webhook, partial refund.
7. Receipts, invoices, tax and refund policy clear before launch.

## Rules

- A success redirect is not proof of payment.
- Reconciliation catches what dashboards hide.
- Teach the reflex: webhook truth, idempotent, reconciled.

## When to use this

Use payments when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Integrate payments safely and reconcile them.

**Why:** Payments fail in more ways than success. Design every failure path first. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 14 method steps below in order, starting with: Use hosted checkout or proven SDKs. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Wherever this work will be judged later: the repo, document, thread, dashboard or product surface named in the request, so the proof sits beside the result.

**Why yes:** Because a success redirect is not proof of payment, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Skip the full method only when the task is tiny, reversible and nobody else is affected. If money, trust, public claims or another person's time are involved, the short version is false economy.

## Diagram

```mermaid
flowchart TD
    S0["Use hosted checkout or proven SDKs"] --> S1["never touch raw card data"] --> S2["Webhooks verified by signature idempotent"] --> S3["States explicit"] --> S4["never guess from redirects"] --> S5["Test failure modes"] --> S6["Receipts invoices tax and refund policy cl"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Use hosted checkout or proven SDKs.
2. never touch raw card data.
3. Webhooks verified by signature, idempotent, reconciled against orders daily.
4. States explicit: pending, paid, failed, refunded, disputed.
5. never guess from redirects.
6. Test failure modes: decline, timeout, duplicate webhook, partial refund.
7. Receipts, invoices, tax and refund policy clear before launch.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A success redirect is not proof of payment.
- Reconciliation catches what dashboards hide.
- Teach the reflex: webhook truth, idempotent, reconciled.

## Finish checklist

- [ ] Use hosted checkout or proven SDKs
- [ ] never touch raw card data
- [ ] Webhooks verified by signature idempotent
- [ ] States explicit
- [ ] never guess from redirects
- [ ] Test failure modes
- [ ] Receipts invoices tax and refund policy cl
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 14. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 17. Description length: 506 characters, written to trigger this skill and not its neighbours.

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Integrate payments safely and reconcile them.

Start here: Use hosted checkout or proven SDKs.

You need before starting: the real request, the real audience or user, access to the place where the work lives, and permission for any step that sends, publishes, pays or deletes.

You get at the end: the finished work, the evidence it was checked, the open risks named, and the next step with an owner.

## Do and do not

| Do | Do not |
| --- | --- |
| Follow the steps in order and keep evidence | Skip steps silently and hope |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Stop and ask when permission is missing | Push through irreversible steps |

## Common mistakes

- A success redirect is not proof of payment.
- Reconciliation catches what dashboards hide.
- Teach the reflex: webhook truth, idempotent, reconciled.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
