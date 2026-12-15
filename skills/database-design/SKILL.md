---
name: database-design
description: Design database schemas that stay correct as data grows. Use when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Database Design

Schemas are promises. Every shortcut becomes a migration someone fears.

## The method

1. Model entities and relations from real questions the app must answer.
2. Constraints in the database, not only app code: unique, foreign keys, checks.
3. Index for actual query patterns; measure before and after.
4. Migrations reversible, backfills batched, never lock big tables blindly.
5. Money and time in exact types; timezones stored in UTC, shown local.
6. Soft delete only with a reason; deleted data still leaks and confuses.

## Rules

- JSON blobs for everything is schema design postponed with interest.
- The database is the last line of correctness; let it enforce.
- Teach the reflex: model questions, constrain, index measured.
