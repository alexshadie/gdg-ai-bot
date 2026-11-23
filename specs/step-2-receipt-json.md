# Step 2 — Receipt photo → JSON

## Goal
The main feature: Gemini reads a receipt photo and returns structured data.

## Behavior
- User sends a photo — the bot replies with the parsed receipt as JSON in a code block
- If the photo is not a receipt — the bot says so politely
- Text messages work as in step 1

## Implementation notes
- Use Gemini structured output with a schema, not parsing free text
- Receipt fields (steps 3–4 rely on them): `is_receipt`, `store`, `date` (as printed), `currency`, `total`, `items`; each item: `name`, `qty`, `price`, `sum`. Amounts are numbers
- `store` and `date` may be null when not printed — do not let the model invent them
- Use the best photo quality Telegram gives; keep it in memory, no files on disk

## Out of scope
Photos sent as files (documents), several receipts in one photo, saving anything.

## Acceptance

### Agent checks
- Standard verification from `AGENTS.md`

### Manual checks
- [ ] Every receipt in `samples/` → valid JSON; `total` matches the receipt
- [ ] A photo of a cat → polite "this is not a receipt"
- [ ] Text messages still get Gemini answers
