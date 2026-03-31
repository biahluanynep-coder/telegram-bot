from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8736337884:AAFGQLVnxslJG0ERTNDa1WRcDEN8zUtrZL8"

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text in ["hi", "hello", "hey"]:
        await update.message.reply_text("Hello 👋")

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))

print("Bot chal raha hai...")
app.run_polling()
