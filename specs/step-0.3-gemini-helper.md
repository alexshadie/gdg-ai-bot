# Step 0.3 — Gemini helper

## Goal
One place that talks to Gemini, ready for every later step. Students only check their key with it.

## Behavior
- `python gemini.py` checks the key: sends a short test request and prints which model answered and the answer
- With a wrong key — a clear message, not a traceback

## Implementation notes
- `ask_gemini` returns the full response: later steps need `.text` and `.parsed`
- Must not block the bot while waiting for Gemini
- If `GEMINI_MODELS` is empty, use `gemini-3.1-flash-lite`
- When all models fail, raise `RuntimeError` with a message the bot can show as is
- Log which model answered and each retry
- README: add "Check your Gemini key" before "Run"; add `403 ... free tier is not available`, `User location is not supported`, `429` and `503` to Troubleshooting

## Out of scope
Any change to `bot.py`: it does not call Gemini yet.

## Acceptance

### Agent checks
- [ ] `python gemini.py` prints the model name and an answer
- [ ] With a wrong key — a clear message, not a traceback
- [ ] With a wrong model first in `GEMINI_MODELS` the helper falls back to the next one (visible in the log)

### Manual checks
- [ ] `python gemini.py` works with my own key
