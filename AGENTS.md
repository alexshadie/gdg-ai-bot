# Workshop Telegram bot with Gemini (DevFest Naryn'26)

## Audience
Beginner students. Code must read top to bottom with no prior Python experience.

## Stack
- Python 3.10+, aiogram 3, google-genai (NOT google-generativeai), python-dotenv
- Long polling. No webhooks, databases, Docker or class abstractions

## Structure
- bot.py — the whole bot in one file, no more than 150 lines
- gemini.py — ask_gemini(contents, config=None): the only place where Gemini is called
- samples/ — receipt photos for testing
- specs/ — one spec per workshop step; this project is built from them
- Each workshop step = one commit tagged step-N. A step adds minimal code on top of the previous one

## Working from specs
- Implement exactly one spec per request. Do only what it says; "Out of scope" means don't touch
- If the spec is ambiguous or conflicts with this file, ask before coding
- Do not edit specs unless asked
- Run only the "Agent checks" from the spec. "Manual checks" are mine: list them for me at the end, don't try to run them
- Don't run Docker, VMs, servers or other long-running commands, and never run `bot.py` against the project's `.env`: it holds a real token and polling never ends. To test startup without secrets, copy the file into a temp folder with an empty `.env` and run it there. If a check needs another OS or a real Telegram chat, it is a manual check
- Never call real APIs (Gemini, Telegram) with keys from `.env`. If a check needs a live call, it is a manual check
- Don't commit, tag or push: I do it after review

## Gemini
- Models come from GEMINI_MODELS (comma-separated, in priority order)
- ask_gemini: on 503/429 retry with backoff of 1, 2, 4 s, then fall back to the next model. Any other error becomes a clear message to the user

## Style
- All user-facing texts (bot replies, errors) and code comments are in English
- Short code comments, explaining "why", not "what"
- Only public, documented library APIs in code; never `_private` members
- Mark each step's new code with `# STEP N:` so students can see what to add
- Entry point goes under `if __name__ == "__main__":` so modules can be imported without starting the bot

## Security
- Secrets only from .env. Never commit .env and never print keys to logs

## Verification
After every change run:
1. `ruff check .` — no errors
2. `python -c "import bot"` (add `gemini` once it exists) — imports resolve, modules load without starting the bot

Then list the manual checks from the spec.
