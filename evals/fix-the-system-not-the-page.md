# Evals: fix-the-system-not-the-page

## Should trigger
- "The header looks different on the tools page."
- "Theme flips between pages after deploy."
- "Buttons are styled five different ways."

## Should not trigger
- "Write copy for the homepage."
- "Fix a typo in the footer."

## Behaviour scenarios

### Page patch offered
Pass: Fixes shared layout/token layer and audits all routes, not one page.

### Brand asset redrawn
Pass: Uses owner's designed assets as provided, flags substitution as regression.

### Three pages checked
Pass: Reports consistency unproven until full route list verified rendered.
