# STEP 3: Telegram bot that parses receipts into readable summaries
import asyncio
import os
import sys

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.utils.chat_action import ChatActionSender
from dotenv import load_dotenv
from google.genai import types
from pydantic import BaseModel, Field

from gemini import ask_gemini

# Load variables from .env into environment
load_dotenv()

# STEP 1: System prompt for Gemini (students edit this)
SYSTEM_PROMPT = "You are a friendly assistant for students. Answer briefly."

# STEP 2: Prompt for extracting receipt data
RECEIPT_PROMPT = (
    "Analyze this image. If not a receipt, set is_receipt to false. If it is, "
    "extract all details. Store and date must be null if not printed. "
    "Currency must be an ISO 4217 code (e.g. KGS, KZT, USD)."
)


# STEP 2: Schema for structured receipt data
class Item(BaseModel):
    name: str
    qty: float
    price: float
    sum: float


class Receipt(BaseModel):
    is_receipt: bool
    store: str | None = Field(default=None, description="Store or merchant name, or null if not printed")
    date: str | None = Field(default=None, description="Date as printed on receipt, or null if not printed")
    currency: str | None = Field(
        default=None,
        description="ISO 4217 currency code (e.g. KGS, KZT, USD), or null if not clear",
    )
    total: float | None = None
    items: list[Item] = []


# STEP 3: Format number dropping useless .0 for whole numbers
def format_num(val: float) -> str:
    return str(int(val)) if val == int(val) else str(val)


# STEP 3: Format parsed receipt into a readable summary for Telegram
def format_receipt(receipt: Receipt) -> str:
    lines = []

    # Store name and date if printed on receipt
    header_parts = [p for p in (receipt.store, receipt.date) if p]
    if header_parts:
        lines.append(f"🧾 {', '.join(header_parts)}")

    # List of purchased items
    for item in receipt.items:
        lines.append(f"• {item.name} × {format_num(item.qty)} = {format_num(item.sum)}")

    # Total amount with ISO currency
    if receipt.total is not None:
        total_str = f"Total: {format_num(receipt.total)}"
        if receipt.currency:
            total_str += f" {receipt.currency}"
        lines.append(total_str)

    return "\n".join(lines)


dp = Dispatcher()


# STEP 0.2: Greet the user and introduce upcoming features on /start
@dp.message(CommandStart())
async def handle_start(message: Message) -> None:
    await message.answer(
        "Hello! I am your workshop bot.\n\n"
        "Here is what I will learn during the workshop:\n"
        "• Chat via Gemini\n"
        "• Reading receipts from photos\n"
        "• Calculating spending totals"
    )


# STEP 3: Send long text, splitting on line boundaries to fit Telegram's limit
async def send_long_message(message: Message, text: str) -> None:
    chunk = ""
    for line in text.splitlines(keepends=True):
        if len(chunk) + len(line) > 4000 and chunk:
            await message.answer(chunk.rstrip())
            chunk = ""
        chunk += line
    if chunk:
        await message.answer(chunk.rstrip())


# STEP 2: Parse receipt photo with Gemini and return structured receipt
@dp.message(F.photo)
async def handle_photo(message: Message, bot: Bot) -> None:
    photo = message.photo[-1]
    # Let the user know the bot is working on the image
    await message.answer("Reading the receipt…")

    # Show "typing..." status while waiting for Gemini to respond
    async with ChatActionSender.typing(bot=bot, chat_id=message.chat.id):
        try:
            # Download photo directly into memory without saving to disk
            photo_file = await bot.download(photo)
            image_part = types.Part.from_bytes(data=photo_file.read(), mime_type="image/jpeg")
            config = types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=Receipt,
            )
            response = await ask_gemini([image_part, RECEIPT_PROMPT], config=config)

            receipt: Receipt | None = response.parsed
            if not receipt or not receipt.is_receipt:
                await message.answer("This does not look like a receipt. Please send a clear photo of a receipt.")
                return

            # STEP 3: Send human-readable receipt summary
            await send_long_message(message, format_receipt(receipt))
        except Exception as e:  # noqa: BLE001 - report error to the user so the bot keeps running
            await message.answer(f"Error: {e}")


# STEP 2: Hint when an image is sent as a file
@dp.message(F.document)
async def handle_document(message: Message) -> None:
    doc = message.document
    mime = doc.mime_type or ""
    name = (doc.file_name or "").lower()
    if mime.startswith("image/") or name.endswith((".jpg", ".jpeg", ".png", ".webp", ".heic")):
        await message.answer("Please send the receipt as a photo, not as a file.")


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
