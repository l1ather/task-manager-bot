import asyncio
import logging
from aiogram import Bot, Dispatcher

from app.config import API_TOKEN
from app.handlers import router
from app.database import init_db

logging.basicConfig(level=logging.INFO)

async def main():
    init_db()
    bot = Bot(API_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
