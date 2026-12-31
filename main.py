import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я ArkhPCbot. Поиск выгодных комплектующих скоро начнётся!"
    )

async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Твой Telegram ID: {update.effective_user.id}"
    )

async def test_notification(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Отлично! Уведомления работают. Скоро подключим поиск объявлений!"
    )

def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise RuntimeError("Не найден BOT_TOKEN")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", get_id))
    app.add_handler(CommandHandler("test", test_notification))

    app.run_polling()

if __name__ == "__main__":
    main()
