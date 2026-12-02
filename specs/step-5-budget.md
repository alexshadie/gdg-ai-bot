# Step 5 — Budget limit (homework)

## Goal
The user sets a spending limit and the bot warns when the session total goes over it.

## Behavior
- `/budget 5000 KGS` — the bot remembers the user's limit for that currency and confirms
- `/budget` without arguments — shows the current limits or explains usage
- After each receipt, if the session total in the receipt's currency is over its limit: "Over budget by 175 KGS"
- Receipts in a currency without a limit change nothing
- `/reset` resets the totals, not the limits

## Implementation notes
- In memory, per user and per currency, next to the totals from step 4
- Currency codes as in the receipt (`KGS`, `KZT`); compare them case-insensitively

## Out of scope
Notifications, categories, persistence, currency conversion.

## Acceptance

### Agent checks
- Standard verification from `AGENTS.md`

### Manual checks
- [ ] `/budget 1000 KGS`, a KGS receipt for 1175 → warning "Over budget by 175 KGS"
- [ ] `/budget 1000 KGS`, a KZT receipt → no warning
- [ ] `/budget 1000` or `/budget abc` → usage hint, no crash
- [ ] Without `/budget` the bot behaves as in step 4
