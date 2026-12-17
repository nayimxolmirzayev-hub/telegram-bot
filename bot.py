

import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")

keyboard = [
    ["🌐 Sayt yaratish"],
    ["🤖 Telegram bot yaratish"],
    ["📞 Aloqa"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! KHAN LEAD AI xizmatiga xush kelibsiz.\n\n"
        "Kerakli xizmatni tanlang:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        )
    )

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🌐 Sayt yaratish":
        await update.message.reply_text(
            "Sayt yaratish xizmatiga buyurtma berish uchun "
            "ismingiz va telefon raqamingizni yuboring."
        )
    elif text == "🤖 Telegram bot yaratish":
        await update.message.reply_text(
            "Telegram bot yaratish xizmatiga buyurtma berish uchun "
            "loyihangiz haqida yozing va telefon raqamingizni yuboring."
        )
    elif text == "📞 Aloqa":
        await update.message.reply_text(
            "Biz bilan bog‘lanish uchun xabaringizni yozing."
        )
    else:
        await update.message.reply_text(
            "Xabaringiz qabul qilindi. Tez orada siz bilan bog‘lanamiz."
        )
        if ADMIN_CHAT_ID:
            await context.bot.send_message(
                chat_id=ADMIN_CHAT_ID,
                text=f"Yangi mijoz:\n{text}"
            )

async def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN sozlanmagan!")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))

    print("KHAN LEAD AI ishga tushdi!")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    import asyncio
    import logging
    logging.basicConfig(level=logging.INFO)
    import asyncio
    asyncio.run(main())
