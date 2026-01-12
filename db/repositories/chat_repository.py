from sqlalchemy import select
from db.models import Chat
from db.db_session import with_session


class ChatRepository:
    @with_session
    async def get_chat(self, chat_id, session=None):
        stmt = select(Chat).where(Chat.chat_id == chat_id)
        result = await session.execute(stmt)
        return result.scalars().first()

    @with_session
    async def create_chat(self, chat_id, chat_name, session=None):
        chat = Chat(chat_id=chat_id, chat_name=chat_name)
        session.add(chat)
        await session.commit()
        return chat
