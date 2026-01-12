from sqlalchemy import Column, ForeignKey, Integer, Table

from db.models import Base

# Промежуточная таблица
association_table = Table(
    'chats_users', Base.metadata,
    Column('user_id', Integer, ForeignKey('users.user_id'), primary_key=True),
    Column('chat_id', Integer, ForeignKey('chats.chat_id'), primary_key=True)
)
