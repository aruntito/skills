---
name: legacy-code
description: Work safely in legacy codebases. Use when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy.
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
