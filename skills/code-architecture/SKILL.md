---
name: code-architecture
description: Design software architecture that stays changeable. Use when starting systems, splitting services, choosing patterns or untangling coupled code.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Code Architecture

Architecture is decisions that are expensive to reverse. Spend thought there, speed elsewhere.

## The method

1. Boundaries around business capabilities, not technical layers alone.
2. Dependencies point one way.
3. cycles are future incidents.
4. Start modular monolith.
5. split services when scale or teams force it.
6. Interfaces small and explicit.
7. data ownership per module.
8. Record architecture decisions with alternatives and revisit triggers.

## Rules

- Microservices for a team of one is distributed self-harm.
- Patterns serve problems, not resumes.
- Teach the reflex: boundaries, one-way deps, decisions recorded.
