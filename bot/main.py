import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from .config import BOT_TOKEN
from .handlers import router
from .db import init_db


async def main():
    try:
        await init_db()

        bot = Bot(token=BOT_TOKEN)
        dp = Dispatcher(storage=MemoryStorage())

        dp.include_router(router)

        print("Bot is running...")

        await dp.start_polling(bot)

    except Exception as e:
        print("BOT CRASHED:", e)


if __name__ == "__main__":
    asyncio.run(main())