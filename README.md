# 🤖 Hugging Face Multimodal Telegram AI Bot

A multimodal AI-powered Telegram bot built using Python, Aiogram, and Hugging Face Transformers.

The bot can interact with users through text, images, and voice messages using different Hugging Face AI pipelines.

## ✨ Features

- 💬 AI Text Chat using TinyLlama
- 📷 Image Captioning using BLIP
- 🎤 Speech-to-Text using Whisper
- 🤖 Telegram Bot integration using Aiogram

## 🧠 AI Models Used

| Feature | Model |
|---|---|
| Text Generation | TinyLlama/TinyLlama-1.1B-Chat-v1.0 |
| Image Captioning | Salesforce/blip-image-captioning-base |
| Speech Recognition | openai/whisper-tiny |

## 🛠️ Technologies

- Python
- Hugging Face Transformers
- PyTorch
- Aiogram
- Telegram Bot API
- FFmpeg

## 📂 Project Structure

Telegram Bot/
├── main.py
├── hf_models.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md

## ⚙️ Installation

Clone the repository:

git clone <your-repository-url>

Install dependencies:

pip install -r requirements.txt

Create a `.env` file:

TELEGRAM_TOKEN=your_telegram_bot_token

FFmpeg must also be installed for Whisper voice transcription.

Run the bot:

python main.py

## 🚀 How It Works

### 💬 Text
Send a text message and TinyLlama generates an AI response.

### 📷 Image
Send a photo and BLIP generates a description of the image.

### 🎤 Voice
Send a Telegram voice message and Whisper converts the speech into text.

## 🔐 Security

API keys and Telegram bot tokens are stored in `.env` and excluded from GitHub using `.gitignore`.

## 👩‍💻 Author

Palak Gupta