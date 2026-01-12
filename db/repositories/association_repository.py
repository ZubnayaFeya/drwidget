from sqlalchemy import select

from config import logger
from db.models import association_table
from db.db_session import with_session


class AssociationRepository:
    @with_session
    async def add_link_user_to_chat(self, user_id, chat_id, session=None):
        exists_stmt = select(association_table).where(
            association_table.c.user_id == user_id,
            association_table.c.chat_id == chat_id
        )
        result = await session.execute(exists_stmt)
        res = result.scalars().first()
        if not res:
            logger.debug(f"Создана ассоциация для юзера {user_id} и чата {chat_id}")
            stmt = association_table.insert().values(user_id=user_id, chat_id=chat_id)
            await session.execute(stmt)
            await session.commit()
