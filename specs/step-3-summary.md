# Step 3 — Readable receipt summary

## Goal
Show the parsed receipt to a human, not as JSON.

## Behavior
Instead of JSON the bot replies with:
```
🧾 Store name, date
• Item × qty = sum
• ...
Total: total currency
```
Missing fields (no date, no store) are skipped, not shown as `None`.

## Implementation notes
- Built from the already parsed receipt, no second Gemini call
- Formatting lives in a separate function `format_receipt` (students tweak it)
- Plain text, no `parse_mode`: item names may contain `*`, `_` and other markup characters
- Numbers without a useless `.0`: `× 1`, not `× 1.0`; `1.442` stays as is
- A long summary is split into several messages like the JSON in step 2: reuse that splitting, don't keep two copies
- `currency` is an ISO 4217 code (`KGS`, not `сом`), so the same currency always looks the same

## Out of scope
Other changes to parsing or the schema (only the `currency` format changes).

## Acceptance

### Agent checks
- [ ] `format_receipt` on a hand-made receipt without date and store returns text with no `None`

### Manual checks
- [ ] Currency shows as an ISO code for every sample (`KGS`, `KZT`)
- [ ] Summary is readable in Telegram on a phone
- [ ] Sums and total match the receipt
