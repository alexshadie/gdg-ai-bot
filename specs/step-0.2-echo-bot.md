# Step 0.2 — Echo bot

## Goal
The smallest working bot: proves the Telegram token and the setup work.

## Behavior
- `/start` — greets the user and lists what the bot will learn during the workshop: chat via Gemini, reading receipts, totals
- Any other text — the bot replies with the same text
- No token in `.env` — the bot says what to put there instead of crashing

## Implementation notes
- README: add a "Run" section (start, stop) and "wrong bot token" to Troubleshooting

## Out of scope
Gemini, photos, voice, commands other than `/start`.

## Acceptance

### Agent checks
- [ ] Without `BOT_TOKEN` in `.env`, `python bot.py` exits with a clear message, not a traceback

### Manual checks
- [ ] The bot starts; `/start` answers; echo works
- [ ] Ctrl+C stops the bot without a traceback
