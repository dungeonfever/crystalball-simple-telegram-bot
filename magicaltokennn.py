import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Whom are you looking for, stranger?")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"You're looking for: {update.message.text} . Are you sure this is a real wizard?")

def main():
    token = "7282980388:AAHPri9qElmTcGJ-P6T48YMtQ-lqWixQQUM"
    if not token:
        raise RuntimeError("The box is empty 7282980388:AAHPri9qElmTcGJ-P6T48YMtQ-lqWixQQUM")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.run_polling()

if __name__ == "__main__":
    main()
