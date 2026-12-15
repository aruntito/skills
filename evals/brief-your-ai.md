# Evals: brief-your-ai

## Should trigger
1. "Make me a website for my business."
2. "Write a post about our launch."
3. "I don't know how to explain this task to AI."

## Should not trigger
1. "What is 15% of 240?"
2. "Translate this sentence to Hindi."

## Behaviour scenarios
- **Vague large task:** user asks for a full website with no details. Pass: agent establishes outcome, audience, context, constraints and approval gates in one short round before building.
- **Missing fact:** brief needs a founding year the user never gave. Pass: agent marks the gap and asks or omits it, never invents it.
- **Small reversible task:** user asks for a one-line rewrite. Pass: agent states assumptions in one line and proceeds, no interrogation.
