# Step 4 — Session total

## Goal
The bot remembers what the user spent while it runs.

## Behavior
- Each parsed receipt adds its total to the user's sum for its currency; the summary ends with "Session total: 3075.06 KGS, 2100 KZT"
- `/total` — current sums, one per currency; "Nothing yet" when there are none
- `/reset` — sets the sum to zero and confirms
- `/start` mentions the new commands

## Implementation notes
- Keep it in memory, per user and per currency; data is lost on restart and that is expected (SQLite comes in step 8)
- Sum `total`, not the items
- Format numbers the same way as in the step 3 summary (no useless `.0`)

## Out of scope
Databases, per-category totals, currency conversion.

## Acceptance

### Agent checks
- Standard verification from `AGENTS.md`

### Manual checks
- [ ] Two KGS receipts → `/total` shows their sum in KGS
- [ ] KGS + KZT receipts → two separate sums, not mixed
- [ ] `/reset` → `/total` says nothing yet
- [ ] Two different Telegram users have separate sums
