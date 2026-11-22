# Workshop Telegram Bot with Gemini (DevFest Naryn'26)

Welcome! In this hands-on workshop, you will build an AI-powered Telegram bot using Python and Google Gemini.

Follow the instructions below to prepare your computer before the workshop starts.

---

## 1. What You Need

Before starting, make sure you have:
- **Python 3.10 or newer** installed on your computer.
- A **Telegram** account (on your phone or desktop app).
- A **Google account** (to access Google AI Studio for the Gemini API).

---

## 2. Get a Telegram Bot Token

1. Open Telegram and search for [@BotFather](https://t.me/BotFather).
2. Start a chat and send the command:
   ```text
   /newbot
   ```
3. Follow the prompts:
   - Enter a friendly display name for your bot (e.g. `My Gemini Bot`).
   - Enter a unique username ending with `bot` (e.g. `my_gemini_naryn_bot`).
4. BotFather will send you a message with your **API token** (e.g. `123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ`). Copy this token — you will need it in step 4.

---

## 3. Get a Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/).
2. Sign in with your Google account.
3. Click the **Get API key** button.
4. Click **Create API key** (create it in a new project if prompted).
5. Copy the generated API key — you will need it in step 4.

---

## 4. Installation

Choose the instructions for your operating system below. Run the commands in your terminal from the project folder.

### macOS

```bash
# 1. Create a virtual environment
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your configuration file
cp .env.example .env
```

### Linux (Debian / Ubuntu)

> **Note:** On Debian and Ubuntu, Python virtual environments require the `python3-venv` package from `apt`.

```bash
# 1. Install system prerequisites (if needed)
sudo apt update && sudo apt install -y python3-venv python3-pip

# 2. Create a virtual environment
python3 -m venv .venv

# 3. Activate it
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create your configuration file
cp .env.example .env
```

### Windows (PowerShell)

Open PowerShell in the project folder:

```powershell
# 1. Create a virtual environment
python -m venv .venv

# 2. Activate it
.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your configuration file
Copy-Item .env.example .env
```

---

### Configure `.env`

Open `.env` in your text editor (VS Code, PyCharm, Notepad, etc.) and paste your keys:

```ini
BOT_TOKEN=paste_your_token_from_BotFather
GEMINI_API_KEY=paste_your_key_from_AI_Studio
GEMINI_MODELS=gemini-3.1-flash-lite,gemini-3.5-flash-lite,gemma-4-26b-a4b-it
```

Replace `paste_your_token_from_BotFather` and `paste_your_key_from_AI_Studio` with your real keys. Keep `GEMINI_MODELS` as is.

> **Security Note:** Never share your `.env` file or commit it to GitHub. It contains your private keys.

---

## 5. Check Your Gemini Key

Before running the bot, check that your Gemini API key is valid and can connect:

```bash
python gemini.py
```

If your key is configured correctly, it will print the model name and a short test reply:

```text
INFO: Model gemini-3.1-flash-lite answered
Model: gemini-3.1-flash-lite
Answer: Hello! How can I help you today?
```

If you see an error, check the **Troubleshooting** section below.

---

## 6. Run the Bot

Make sure your virtual environment is activated, then start the bot:

```bash
python bot.py
```

To stop the bot, press `Ctrl+C` in your terminal.

---

## 7. How the Workshop Works

- **You build the bot:** During the workshop, you will edit `bot.py` step by step.
- **Falling behind?** If you get stuck or miss a step, you can catch up at any time by downloading a ZIP archive of that step:
  ```text
  https://github.com/alexshadie/gdg-ai-bot/archive/refs/tags/step-N.zip
  ```
  *(Replace `step-N` with the step tag, such as `step-1`, `step-2`, etc.)*
  Extract the ZIP, copy your `.env` file into the new folder, and continue from there!
- **Behind the scenes:** This repository was built by an AI agent guided by [AGENTS.md](AGENTS.md) and the step specifications in [specs/](specs/).

---

## 8. Troubleshooting

### Wrong bot token / `TelegramUnauthorizedError`
- If you see `TelegramUnauthorizedError: Unauthorized`, check that `BOT_TOKEN` in `.env` is correct.
- Make sure there are no extra spaces, quotes, or line breaks around the token.
- You can verify your token or get a new one from [@BotFather](https://t.me/BotFather).

### `403 Forbidden` / `free tier is not available`
- If you see `403 ... free tier is not available in your country` or organization:
  - Google AI Studio free tier might not be available for Google Workspace (school or organization) accounts. Try signing in with a personal `@gmail.com` account and generate a new key.
  - Check whether billing or a paid project is required for your account type.

### `User location is not supported`
- Gemini API access may be restricted depending on your geographic region or network IP.
- Ensure you are in a [supported country or region](https://ai.google.dev/gemini-api/docs/available-regions) for Google AI Studio.
- If using a VPN or proxy, ensure it routes through a supported region or try disconnecting from restricted networks.

### `429` / Rate Limit or Quota Exceeded
- The Gemini API free tier allows a limited number of requests per minute (RPM) and per day (RPD).
- `gemini.py` will automatically retry temporary rate limits with backoff (1s, 2s, 4s) and fall back to alternative models in `GEMINI_MODELS`.
- If all models exhaust their quota, wait a minute before sending another request.

### `503` / Service Unavailable
- The Gemini servers are temporarily overloaded or undergoing maintenance.
- `gemini.py` automatically retries 503 errors before falling back to the next model in `GEMINI_MODELS`.
- If the issue persists across all models, wait a short while and try again.

### `python` or `python3` not found
- **Windows:** Re-run the Python installer from [python.org](https://www.python.org/). Make sure to check the box **"Add python.exe to PATH"** on the first screen. You can also try using `py` instead of `python`.
- **macOS:** Install Python via Homebrew (`brew install python`) or download the installer from [python.org](https://www.python.org/).
- **Linux:** Install Python via `sudo apt update && sudo apt install -y python3 python3-pip`.

### `venv` not activated
- When the virtual environment is active, your terminal prompt starts with `(.venv)`.
- **Windows PowerShell:** If you see an error like `running scripts is disabled on this system`, run:
  ```powershell
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
  ```
  and then run `.venv\Scripts\Activate.ps1` again.
  Alternatively, open Command Prompt (`cmd.exe`) and run:
  ```cmd
  .venv\Scripts\activate.bat
  ```

### `ModuleNotFoundError`
- Ensure your virtual environment is activated (you should see `(.venv)` in your terminal prompt).
- Make sure all dependencies were installed:
  ```bash
  pip install -r requirements.txt
  ```

### `ensurepip is not available` on Linux
- On Debian and Ubuntu systems, Python packages do not include `pip` or `venv` by default. Run:
  ```bash
  sudo apt update && sudo apt install -y python3-venv python3-pip
  ```
  Then remove the incomplete environment (`rm -rf .venv`) and create it again.
