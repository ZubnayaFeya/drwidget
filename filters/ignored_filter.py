from aiogram import types
from config import logger


def ignore_if_ignored(func):
    async def wrapper(message: types.Message):
        if "#ignored" in message.text:
            logger.info("Игнорируем сообщение с тегом #ignored")
            return
        await func(message)
    return wrapper
