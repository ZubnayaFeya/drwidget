from aiogram import types

from config import logger


# Обработчик команды /start
async def cmd_start(message: types.Message):
    logger.info(f'Был запущен бот в группе {message.chat.title}, id группы {message.chat.id}')
    #todo тут надо добавить чат в бд в котором запустили бота
    await message.answer("Привет! Я бот для отслеживания дней рождения.")
