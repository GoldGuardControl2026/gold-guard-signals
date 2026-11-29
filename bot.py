
import os
import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

# Public gold price feed
PRICE_URL = "https://api.gold-api.com/price/XAU"

async def get_gold_price():
    try:
        response = requests.get(PRICE_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data["price"])
    except Exception as error:
        logging.exception("Gold price error: %s", error)
        return None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡️ أهلاً بك في Gold Guard\n\n"
        "استخدم /gold لمعرفة سعر الذهب\n"
        "استخدم /status لفحص البوت\n"
        "استخدم /help للمساعدة"
    )

async def gold(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = await get_gold_price()

    if price is None:
        await update.message.reply_text(
            "⚠️ تعذر جلب سعر الذهب حالياً. حاول لاحقاً."
        )
        return

    await update.message.reply_text(
        f"🟡 GOLD GUARD\n\n"
        f"سعر الذهب XAUUSD: {price:.2f}\n\n"
        "هذه قراءة سعرية وليست توصية دخول."
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟢 Gold Guard يعمل.\n"
        "مصدر السعر: Gold API\n"
        "التداول الآلي: متوقف"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - تشغيل البوت\n"
        "/gold - سعر الذهب\n"
        "/status - حالة البوت\n"
        "/help - المساعدة"
    )

def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gold", gold))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))

    app.run_polling()

if __name__ == "__main__":
    main()
