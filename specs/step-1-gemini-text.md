# Step 1 — Answer text with Gemini

## Goal
The bot stops echoing and talks through Gemini; students play with the system prompt.

## Behavior
- Any text — an answer from Gemini
- While waiting, Telegram shows "typing…"
- If Gemini fails — the user sees the error message, the bot keeps running

## Implementation notes
- `SYSTEM_PROMPT` constant at the top of `bot.py` (students edit it): a friendly assistant for students that answers briefly
- Send it as a system instruction, not glued to the user's text
- Echo is replaced, not kept alongside

## Out of scope
Chat history (each message is answered on its own), photos.

## Acceptance

### Agent checks
- Standard verification from `AGENTS.md`

### Manual checks
- [ ] "hi" → a meaningful short answer
- [ ] "typing…" is visible while waiting
- [ ] With a wrong `GEMINI_API_KEY` — a clear message in the chat, the bot does not crash
- [ ] Changing `SYSTEM_PROMPT` to "answer like a pirate" changes the style after restart
