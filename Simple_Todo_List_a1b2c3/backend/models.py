from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, index=True)
    check = Column(Boolean, default=False)
    inner_tasks = relationship("InnerTask", back_populates="parent_task", cascade="all, delete-orphan")

class InnerTask(Base):
    __tablename__ = 'inner_tasks'

    id = Column(Integer, primary_key=True, index=True)
    main_text = Column(String, index=True)
    check = Column(Boolean, default=False)
    parent_task_id = Column(Integer, ForeignKey('tasks.id'))
    parent_task = relationship("Task", back_populates="inner_tasks")