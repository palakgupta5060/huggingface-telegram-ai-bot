import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from config import TELEGRAM_TOKEN
from hf_models import chatbot, image_captioner, speech_recognizer

# Create Bot
bot = Bot(token=TELEGRAM_TOKEN)

# Create Dispatcher
dp = Dispatcher()


# Start Command
@dp.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "👋 Hello!\n\n"
        "I am your AI Telegram Bot.\n"
        "Send me a message or an image!"
    )


# Help Command
@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "Available commands:\n"
        "/start\n"
        "/help\n\n"
        "💬 Send text to chat with AI\n"
        "📷 Send an image for image analysis"
    )


# Photo Handler
# IMPORTANT: Keep this ABOVE the general chat handler
@dp.message(F.photo)
async def handle_photo(message: Message):
    await message.answer("📷 Analyzing image...")

    # Get highest-quality photo
    photo = message.photo[-1]

    # Get file information
    file = await bot.get_file(photo.file_id)

    # Download image
    image_path = "received_image.jpg"

    await bot.download_file(
        file.file_path,
        destination=image_path
    )

    # Analyze image using Hugging Face BLIP
    result = image_captioner(image_path)

    # Get generated caption
    caption = result[0]["generated_text"]

    # Send caption to Telegram
    await message.answer(
        f"🖼️ Image Description:\n\n{caption}"
    )
@dp.message(F.voice)
async def handle_voice(message: Message):
    await message.answer("🎤 Converting voice to text...")

    # Get voice file
    file = await bot.get_file(message.voice.file_id)

    # Download voice message
    voice_path = "voice_message.ogg"

    await bot.download_file(
        file.file_path,
        destination=voice_path
    )

    # Convert speech to text using Whisper
    result = speech_recognizer(voice_path)

    text = result["text"]

    # Send transcription
    await message.answer(
        f"📝 You said:\n\n{text}"
    )

# AI Chat Handler
@dp.message(F.text)
async def chat_with_ai(message: Message):

    await message.answer("🤖 Thinking...")

    messages = [
        {
            "role": "user",
            "content": message.text
        }
    ]

    prompt = chatbot.tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    response = chatbot(
        prompt,
        max_new_tokens=100,
        do_sample=True,
        temperature=0.7,
        return_full_text=False
    )

    answer = response[0]["generated_text"].strip()

    await message.answer(answer)


# Start Bot
async def main():
    print("✅ Bot is running...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())