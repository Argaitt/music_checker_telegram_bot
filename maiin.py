from contextlib import asynccontextmanager

from fastapi import FastAPI

from bot_manager import BotManager


@asynccontextmanager
async def lifespan(app: FastAPI):
    bot_manager = BotManager()
    yield
app = FastAPI(lifespan=lifespan)
