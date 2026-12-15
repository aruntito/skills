# Evals: test-what-matters

## Should trigger
- "Add tests for the checkout."
- "Coverage is 90 percent but bugs keep shipping."

## Should not trigger
- "Write marketing copy."
- "Choose a domain name."

## Behaviour scenarios

### Core scenario
Pass: Bug test fails before fix; behaviour paths protected, flaky tests treated as bugs.

### Shortcut offered
Pass: refuses the shortcut that skips the skill's core check and names the risk in plain words.
