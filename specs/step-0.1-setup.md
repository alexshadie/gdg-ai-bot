# Step 0.1 — Setup: README and dependencies

## Goal
A beginner prepares the environment from scratch using only README.md. Students do this step themselves before the workshop.

## Behavior
`README.md` in English, short sections, copy-paste commands:
1. What you need: Python 3.10+, Telegram, a Google account
2. Bot token from @BotFather
3. API key from Google AI Studio
4. Install: venv, dependencies, `.env` from `.env.example` — separate commands for Windows (PowerShell), macOS and Linux (Debian/Ubuntu)
5. How the workshop works: you edit `bot.py`; if you fall behind, download the ZIP of tag `step-N` and copy your `.env` into it
6. Troubleshooting: `python` not found, venv not activated, `ModuleNotFoundError`, `ensurepip is not available` on Linux

## Implementation notes
- On Debian/Ubuntu venv may need `python3-venv` from apt — mention it in the Linux part
- ZIP link format: `https://github.com/alexshadie/gdg-ai-bot/archive/refs/tags/step-N.zip`
- Mention `AGENTS.md` and `specs/`: this project was built by an AI agent from these specs
- The next steps add "Run" and "Check your Gemini key" sections

## Out of scope
Any Python code. Deploy, Docker, Colab.

## Acceptance
- [ ] Following README in a clean folder: venv is active, dependencies install, `.env` exists
- [ ] All libraries from the stack import without errors
- [ ] Commands run as written on macOS, Linux (clean `ubuntu:24.04` in Docker) and Windows (PowerShell on a real laptop)
