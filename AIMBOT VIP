import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 WELCOME TO VANTA STORE 🔥\n\n"
        "🛒 Our Digital Store\n"
        "⭐ Telegram Stars Payments\n"
        "📩 Automatic File Delivery\n\n"
        "More products coming soon!"
    )

app = Application.builder().token(
    os.environ["BOT_TOKEN"]
).build()

app.add_handler(CommandHandler("start", start))
app.run_polling()
