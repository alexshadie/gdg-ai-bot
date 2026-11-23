# STEP 1: Telegram bot that answers via Gemini
import asyncio
import os
import sys

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.utils.chat_action import ChatActionSender
from dotenv import load_dotenv

from gemini import ask_gemini

# Load variables from .env into environment
load_dotenv()

# STEP 1: System prompt for Gemini (students edit this)
SYSTEM_PROMPT = "You are a friendly assistant for students. Answer briefly."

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


# STEP 1: Answer text messages with Gemini
@dp.message()
async def handle_text(message: Message, bot: Bot) -> None:
    if not message.text:
        return

    # Show "typing..." status while waiting for Gemini to respond
    async with ChatActionSender.typing(bot=bot, chat_id=message.chat.id):
        try:
            config = {"system_instruction": SYSTEM_PROMPT}
            response = await ask_gemini(message.text, config=config)
            await message.answer(response.text or "No answer from Gemini.")
        except Exception as e:  # noqa: BLE001 - report error to the user so the bot keeps running
            await message.answer(f"Error: {e}")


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
