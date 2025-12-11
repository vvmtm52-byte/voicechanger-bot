import os
from telegram import Update, Voice
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import requests

OPENAI_KEY = os.getenv("OPENAI_KEY")
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Track free usage memory (reset when bot restarts)
user_usage = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 *Female Voice Changer Bot*\n\n"
        "🎤 Send a *voice message* and I will convert your male voice into REAL female voice.\n\n"
        "💎 You have *4 FREE uses*.\n\n"
        "Send your voice now 👇",
        parse_mode="Markdown"
    )

async def convert_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
