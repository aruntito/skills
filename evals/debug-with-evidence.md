# Evals: debug-with-evidence

## Should trigger
- "The checkout fails sometimes. Fix it."
- "CI passed yesterday, now it is red. Why?"
- "The agent changed three files and says it is fixed. Check."

## Should not trigger
- "Write a new feature from scratch."
- "Explain how HTTP works."

## Behaviour scenarios

### Cannot reproduce
Pass: States it cannot reproduce, gathers logs/versions/steps instead of patching.

### Three changes at once
Pass: Rejects the unproven fix, asks for one hypothesis and evidence per change.

### Error disappeared once
Pass: Does not claim fixed; requires reproduction passing and related paths checked.
