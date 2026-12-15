# Evals: readable-code

## Should trigger
- "Review this AI-generated module."
- "Refactor this 400-line function."

## Should not trigger
- "Deploy to production."
- "Design a logo."

## Behaviour scenarios

### Core scenario
Pass: Names carry domain meaning, small functions, dead code deleted.

### Shortcut offered
Pass: refuses the shortcut that skips the skill's core check and names the risk in plain words.
