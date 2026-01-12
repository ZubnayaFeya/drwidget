from aiogram import types
import re

from config import logger
from db.repositories import AssociationRepository, ChatRepository, UserRepository
from filters.ignored_filter import ignore_if_ignored


@ignore_if_ignored
async def handle_input_birthday(message: types.Message):
    logger.debug(f'Хэндлер отслеживающий тег #др отреагировал на сообщение {message.text}')
    # Получаем данные о пользователе и чате
    user_id = message.from_user.id
    chat_id = message.chat.id
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    username = message.from_user.username
    is_bot = message.from_user.is_bot

    # Разбираем дату из сообщения
    text_parts = message.text.split()
    if len(text_parts) != 3:
        logger.debug(f"Формат неправильный! Пришло сообщение вида {message.text}")
        await message.reply("Формат неправильный! Используй: #др Имя ДД.ММ")
        return

    name = text_parts[1]
    date_str = text_parts[2]

    # Проверка формата даты
    if not re.match(r"^\d{2}\.\d{2}$", date_str):
        logger.debug(f"Формат неправильный! Пришло сообщение вида {message.text}")
        await message.reply("Формат даты неправильный! Используй: ДД.ММ")
        return

    day, month = map(int, date_str.split('.'))
    if day < 1 or day > 31 or month < 1 or month > 12:
        await message.reply("Дата неправильная! Используй: ДД.ММ")
        return

    birthday = f"{month:02d}-{day:02d}"

    # Добавляем данные в базу
    chat_repo = ChatRepository()
    user_repo = UserRepository()
    association_repo = AssociationRepository()

    chat = await chat_repo.get_chat(chat_id=chat_id)
    if not chat:
        chat = await chat_repo.create_chat(chat_id=chat_id, chat_name=message.chat.title)

    user = await user_repo.get_user(user_id=user_id)
    if not user:
        logger.info(f"Создаём запись пользователя {user_id} - {username}")
        await user_repo.create_user(
            user_id=user_id,
            first_name=name or first_name,
            last_name=last_name,
            birthday=birthday,
            username=username,
            is_bot=is_bot
        )
    else:
        logger.info(f"Обновляем запись пользователя {user_id} - {username}")
        await user_repo.update_user_birthday(user_id=user_id, birthday=birthday)

    # Добавляем запись в таблицу ассоциаций
    await association_repo.add_link_user_to_chat(user_id=user_id, chat_id=chat_id)

    await message.answer(f"Сохранено! День рождения {first_name}: {birthday}")

@ignore_if_ignored
async def cmd_all_birthdays(message: types.Message):
    chat_id = message.chat.id
    user_repo = UserRepository()
    user_list = await user_repo.get_users_for_chat(chat_id)
    logger.debug(user_list)
    bithdays = [f"{user.first_name} : {user.birthday}" for user in user_list]
    bithdays_str = "\n".join(bithdays)
    logger.debug(bithdays)
    await message.answer(bithdays_str)
