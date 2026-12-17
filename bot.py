
import os
import json
from telegram import (
    Update, InlineKeyboardButton,
    InlineKeyboardMarkup, LabeledPrice
)
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    CallbackQueryHandler, PreCheckoutQueryHandler,
    ContextTypes, filters
)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])
PRICE = 10
DATA_FILE = "product.json"

def load_product():
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except:
        return {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🛒 BUY FILE", callback_data="buy")]]
    await update.message.reply_text(
        "🔥 WELCOME TO VANTA STORE 🔥\n\n"
        "📁 Premium Digital Files\n"
        "⭐ Pay securely with Telegram Stars\n"
        "📩 Automatic delivery",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    if not update.message.document:
        return

    product = {
        "file_id": update.message.document.file_id,
        "name": update.message.document.file_name
    }
    with open(DATA_FILE, "w") as f:
        json.dump(product, f)

    await update.message.reply_text("✅ Product uploaded!")

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    product = load_product()
    if not product:
        await query.message.reply_text("📁 Product coming soon!")
        return

    await context.bot.send_invoice(
        chat_id=query.message.chat_id,
        title=product["name"][:32],
        description="VANTA STORE Digital File",
        payload="vanta_product_1",
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice("Digital File", PRICE)]
    )

async def precheckout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.pre_checkout_query.answer(ok=True)

async def paid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.successful_payment:
        product = load_product()
        if product:
            await update.message.reply_document(
                document=product["file_id"],
                caption="✅ Payment successful!\n🔥 Thank you for VANTA STORE!"
            )

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Document.ALL, upload))
    app.add_handler(CallbackQueryHandler(buy, pattern="^buy$"))
    app.add_handler(PreCheckoutQueryHandler(precheckout))
    app.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, paid))
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

import asyncio
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

