
import os
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.environ["BOT_TOKEN"]
TURKEY = ZoneInfo("Europe/Istanbul")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 أهلاً بك في FRATY OTC 1M\n\n"
        "💱 السوق: OTC فقط\n"
        "⏱️ مدة الصفقة: دقيقة واحدة\n"
        "🎯 فلتر القوة: 80% أو أكثر\n"
        "🇹🇷 توقيت تركيا\n"
        "🚫 بدون تنفيذ تلقائي\n\n"
        "اكتب /status لمعرفة حالة البوت."
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.now(TURKEY).strftime("%H:%M:%S")
    await update.message.reply_text(
        "📊 FRATY OTC 1M\n"
        "🟢 البوت يعمل\n"
        f"🕒 توقيت تركيا: {now}\n"
        "💱 OTC: بانتظار ربط مصدر البيانات\n"
        "⏱️ مدة الصفقة: 60 ثانية\n"
        "🚫 لا توجد إشارات وهمية"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - تشغيل البوت\n"
        "/status - حالة البوت\n"
        "/help - المساعدة"
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))
    app.run_polling()

if __name__ == "__main__":
    main()
