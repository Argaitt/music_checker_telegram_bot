import asyncio
import os
import tempfile

import numpy as np
import tensorflow_hub as hub
import tensorflow as tf
from telegram import Update
from pydub import AudioSegment
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters



class BotManager:

    def __init__(self):
        self.bot = None
        self.model = hub.load('https://tfhub.dev/google/yamnet/1')
        self.TELEGRAM_BOT_TOKEN='8021247025:AAG7DIgWKVE51QsIoUqeAfMpKCj4f5QCZ-c'

    async def start_bot(self):
        self.bot = Application.builder().token(self.TELEGRAM_BOT_TOKEN).build()
        self.bot.add_handler(CommandHandler('start', BotManager.start))
        self.bot.add_handler(MessageHandler(filters.AUDIO, self.handle_audio))
        await self.bot.initialize()
        await self.bot.start()
        asyncio.create_task(self.bot.updater.start_polling())

    async def stop_bot(self):
        await self.bot.stop()
        await self.bot.shutdown()


    async  def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            'Привет! Я бот для распознавания жанра музыки для тестового задания. '
            'Отправь сообщение с прикрепленным музыкальным файлом что бы узнать его жанр и '
            'получить дополнительную информацию в соответсвии с тестовым заданием')

    async def handle_audio(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        audio_file = await update.message.audio.get_file()
        project_dir = os.path.dirname(os.path.abspath(__file__))
        temp_dir = os.path.join(project_dir, 'temp_files')
        os.makedirs(temp_dir, exist_ok=True)

        with tempfile.NamedTemporaryFile(mode='wb', suffix='.mp3', delete=False, dir=temp_dir) as tmp_mp3_file:
            await audio_file.download_to_drive(tmp_mp3_file.name)

            try:
                audio = AudioSegment.from_mp3(tmp_mp3_file.name)
                waw_data = audio.export('fromat="wav').read()
                waveform, sr = tf.audio.decode_wav(waw_data)
                waveform = tf.squeeze(waveform, axis=-1)
                scores, embedings, spectogram = self.model(waveform)
                class_names = self.model.class_names
                top1_indices = np.argsort(scores.numpy().mean(axis=0))[-1:][::-1]
                await Update.message.reply_text(
                    f'{[(class_names[i], scores.numpy().mean(axis=0)[i]) for i in top1_indices]}')
            except Exception as e:
                await update.message.reply_text(f'Ошибка: {e}')


