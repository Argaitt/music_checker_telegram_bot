from contextlib import asynccontextmanager

from fastapi import FastAPI

import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Отключает все логи
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'  # Отключает oneDNN
os.environ['TF_CPP_MIN_VLOG_LEVEL'] = '0'  # Отключает verbose

from bot_manager import BotManager




@asynccontextmanager
async def lifespan(app: FastAPI):

    bot_manager = BotManager()
    await bot_manager.start_bot()
    yield
    await bot_manager.stop_bot()
app = FastAPI(lifespan=lifespan)
