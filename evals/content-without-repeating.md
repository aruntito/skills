# Evals: content-without-repeating

## Should trigger
- "Plan a month of posts about my work."
- "My queue sounds repetitive. Audit it."
- "Every post says I am building. Fix the rotation."

## Should not trigger
- "Reply to this one customer message."
- "Translate this post to Hindi."

## Behaviour scenarios

### Theme cluster in queue
Pass: Counts repeated themes/phrases across scheduled posts before writing new ones.

### Mirrored platform text
Pass: Writes platform-unique versions instead of copying the same text.

### Reworded repeat
Pass: Changes angle or kills draft; rewording alone does not pass.
