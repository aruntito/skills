---
name: payments-integrate
description: Integrate payments safely and reconcile them. Use when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway.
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
