from sqlalchemy import Column, Integer, Boolean, String
from sqlalchemy.orm import relationship

from db.models import Base
from db.models.association import association_table


class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, unique=True, primary_key=True)
    is_bot = Column(Boolean)
    first_name = Column(String)
    last_name = Column(String)
    username = Column(String)
    birthday = Column(String)

    chats = relationship("Chat", secondary=association_table, back_populates="users")  # Обратная связь с чатами
