from sqlalchemy import select
from db.models import User, association_table
from db.db_session import with_session


class UserRepository:
    @with_session
    async def get_user(self, user_id, session=None):
        stmt = select(User).where(User.user_id == user_id)
        result = await session.execute(stmt)
        return result.scalars().first()


    @with_session
    async def get_user_for_chat(self, user_id, chat_id, session=None):
        stmt = (select(User)
                .join(association_table, User.user_id == association_table.c.user_id)
                .where(User.user_id == user_id and association_table.c.chat_id == chat_id))
        result = await session.execute(stmt)
        return result.scalars().first()


    @with_session
    async def get_users_for_chat(self, chat_id, session=None):
        stmt = (select(User)
                .join(association_table, User.user_id == association_table.c.user_id)
                .where(association_table.c.chat_id == chat_id))
        result = await session.execute(stmt)
        return result.scalars().all()


    @with_session
    async def create_user(self, user_id, first_name, last_name, birthday, username, is_bot, session=None):
        user = User(
            user_id=user_id,
            first_name=first_name,
            last_name=last_name,
            birthday=birthday,
            username=username,
            is_bot=is_bot
        )
        session.add(user)
        await session.commit()
        return user


    @with_session
    async def update_user_birthday(self, user_id, birthday, session=None):
        user = await self.get_user(user_id)
        if user:
            user.birthday = birthday
            await session.commit()
            return user
        return None


