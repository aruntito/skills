# Evals: ui-states

## Should trigger
- "Build this dashboard screen."
- "The list page looks broken when there is no data."

## Should not trigger
- "Write the API endpoint."
- "Name this product."

## Behaviour scenarios

### Core scenario
Pass: Empty state gets explanation plus one filling action; loading/error/success all deliberate.

### Shortcut offered
Pass: refuses the shortcut that skips the skill's core check and names the risk in plain words.
