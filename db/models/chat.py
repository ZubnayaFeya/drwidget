from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from db.models import Base
from db.models.association import association_table


class Chat(Base):
    __tablename__ = "chats"
    chat_id = Column(Integer, unique=True, primary_key=True)
    chat_name = Column(String)
    users = relationship("User", secondary=association_table, back_populates="chats")  # Связываем с пользователями через association_table
