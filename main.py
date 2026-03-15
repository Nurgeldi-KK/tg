import asyncio
from aiogram import Bot, Dispatcher
from config import TOKEN
import database as db
import handlers

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    await db.init_db()
    dp.include_router(handlers.router)
    print("Бот в сети!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())