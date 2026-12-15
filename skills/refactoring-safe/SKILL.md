---
name: refactoring-safe
description: Refactor code without breaking behaviour. Use when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Refactoring Safe

Refactoring changes structure, not behaviour. Prove behaviour stayed.

## The method

1. Tests or characterisation checks before touching.
2. Small steps, each committed green.
3. never refactor and feature in one change.
4. Rename and extract before rewriting.
5. deletion is the best refactor.
6. Review diff for accidental behaviour changes line by line.
7. Stop when the next feature is easier.
8. perfection is not the goal.

## Rules

- Big-bang rewrites fail quietly for months.
- No tests means refactor is gambling.
- Teach the reflex: tests first, small steps, behaviour proven.
