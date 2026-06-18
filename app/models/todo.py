from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

# models/todo.py

from app.db.base import Base


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)