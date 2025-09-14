from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "ВСТАВЬ_СВОЙ_ТОКЕН_ЗДЕСЬ"

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌱 Приветствую в Пространстве ОРИ!\n\n"
        "📌 Доступные команды:\n"
        "/zov - получить зов дня\n"
        "/anketa - заполнить анкету\n"
        "/ori - что такое ОРИ\n"
        "/help - помощь"
    )

# /zov
async def zov(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📜 Сегодняшний зов: вспомни, Кто Ты Есть!")

# /anketa
async def anketa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📝 Анкета:\n1. Имя\n2. Род\n3. Дата рождения\n...")

# /ori
async def ori(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌀 ОРИ — Определение Родового Имени...")

# /help
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📖 Доступные команды: /zov /anketa /ori /help")

# Запуск бота
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("zov", zov))
    app.add_handler(CommandHandler("anketa", anketa))
    app.add_handler(CommandHandler("ori", ori))
    app.add_handler(CommandHandler("help", help_cmd))

    print("🤖 Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
