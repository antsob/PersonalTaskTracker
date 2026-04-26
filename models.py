from sqlalchemy import Column, String, Integer, Boolean
from database import Base

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String, nullable=True)
    is_done = Column(Boolean, default=False)
