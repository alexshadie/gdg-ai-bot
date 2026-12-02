# Step 5 — Budget limit (homework)

## Goal
The user sets a spending limit and the bot warns when the session total goes over it.

## Behavior
- `/budget 5000` — the bot remembers the user's limit and confirms
- `/budget` without a number — shows the current limit or explains usage
- After each receipt, if the session total is over the limit: "Over budget by X"
- Without a limit nothing changes
- `/reset` resets the total, not the limit

## Implementation notes
- In memory, next to the totals from step 4

## Out of scope
Notifications, categories, persistence.

## Acceptance

### Agent checks
- Standard verification from `AGENTS.md`

### Manual checks
- [ ] `/budget 1000`, a receipt for 1175 → warning "Over budget by 175"
- [ ] `/budget abc` → usage hint, no crash
- [ ] Without `/budget` the bot behaves as in step 4
