# STEP 0.2: Echo bot
import asyncio
import os
import sys

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

# Load variables from .env into environment
load_dotenv()

dp = Dispatcher()


# STEP 0.2: Greet the user and introduce upcoming features on /start
@dp.message(CommandStart())
async def handle_start(message: Message) -> None:
    text = (
        "Hello! I am your workshop bot.\n\n"
        "Here is what I will learn during the workshop:\n"
        "• Chat via Gemini\n"
        "• Reading receipts from photos\n"
        "• Calculating spending totals"
    )
    await message.answer(text)


# STEP 0.2: Reply with the exact same text for any other text message
@dp.message()
async def handle_echo(message: Message) -> None:
    if message.text:
        await message.answer(message.text)


async def main() -> None:
    token = os.getenv("BOT_TOKEN")
    # Explain how to configure the token instead of failing with a crash
    if not token or token == "paste_your_token_from_BotFather":
        sys.exit(
            "Error: BOT_TOKEN is missing or not set in .env.\n"
            "Please get a bot token from @BotFather and add it to .env:\n"
            "BOT_TOKEN=your_bot_token"
        )

    bot = Bot(token=token)
    # Start polling updates from Telegram
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        # Ignore Ctrl+C to avoid displaying a traceback on stop
        pass
