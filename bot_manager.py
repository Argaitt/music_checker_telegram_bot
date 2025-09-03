import asyncio

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


class BotManager:
    TELEGRAM_BOT_TOKEN=''
    def __init__(self):
        self.bot = Application.builder().token(self.TELEGRAM_BOT_TOKEN).build()
        self.bot.add_handler(CommandHandler('start', BotManager.start))
        self.bot.initialize()
        self.bot.start()
        asyncio.create_task(self.bot.updater.start_polling())

    def __del__(self):
        self.bot.stop()
        self.bot.shutdown()


    def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
        update.message.reply_text('''Привет! Я бот для распознавания жанра музыки для тестового задания. '
                                  'Отправь сообщение с прикрепленным музыкальным файлом что бы узнать его жанр и получить 
                                  дополнительную информацию в соответсвии с тестовым заданием''')