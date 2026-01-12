from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from config import BOT_TOKEN, logger
from contextlib import asynccontextmanager

from db.db_session import async_engine
from handlers.birthdays import handle_input_birthday, cmd_all_birthdays
from handlers.start import cmd_start


@asynccontextmanager
async def lifespan():
    try:
        yield
    finally:
        await async_engine.dispose()


# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Регистрация обработчиков
dp.message.register(cmd_start, Command("start"))
dp.message.register(cmd_all_birthdays, Command("все_др"))
dp.message.register(handle_input_birthday, lambda message: "#др" in message.text)

# Запуск бота
async def main():
    async with lifespan():
        try:
            await dp.start_polling(bot)
        except KeyboardInterrupt:
            logger.info("Прервано пользователем. Завершение работы...")
        finally:
            await bot.session.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
