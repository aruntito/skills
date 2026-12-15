---
name: legacy-code
description: Work safely in legacy codebases. Use when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. Covers: map entry points, data flows and who depends on what before changing; characterisation tests around the area you must touch; strangle fig; document surprises as you find them for the next person. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Legacy Code

Legacy code is code that makes money and lacks tests. Respect both facts.

## The method

1. Map entry points, data flows and who depends on what before changing.
2. Characterisation tests around the area you must touch.
3. Strangle fig: new capability beside old, migrate traffic gradually.
4. Document surprises as you find them for the next person.
5. Budget modernisation as risk reduction with measurable payoff.

## Rules

- Rewrites underestimate hidden behaviour every time.
- The original authors had constraints you cannot see.
- Teach the reflex: map, characterise, strangle gradually.

## When to use this

Use legacy-code when when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Map entry points data flows and who depend"] --> S1["Characterisation tests around the area you"] --> S2["Strangle fig"] --> S3["Document surprises as you find them for th"] --> S4["Budget modernisation as risk reduction wit"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Map entry points, data flows and who depends on what before changing.
2. Characterisation tests around the area you must touch.
3. Strangle fig: new capability beside old, migrate traffic gradually.
4. Document surprises as you find them for the next person.
5. Budget modernisation as risk reduction with measurable payoff.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Rewrites underestimate hidden behaviour every time.
- The original authors had constraints you cannot see.
- Teach the reflex: map, characterise, strangle gradually.

## Finish checklist

- [ ] Map entry points data flows and who depend
- [ ] Characterisation tests around the area you
- [ ] Strangle fig
- [ ] Document surprises as you find them for th
- [ ] Budget modernisation as risk reduction wit
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
