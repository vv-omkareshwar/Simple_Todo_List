from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)
    check = Column(Boolean, default=False)
    inner_tasks = relationship("InnerTask", back_populates="parent_task", cascade="all, delete-orphan")

class InnerTask(Base):
    __tablename__ = 'inner_tasks'

    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)
    check = Column(Boolean, default=False)
    parent_task_id = Column(Integer, ForeignKey('tasks.id'))
    parent_task = relationship("Task", back_populates="inner_tasks")

# Database setup
engine = create_engine('sqlite:///todo_list.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def get_all_tasks():
    session = Session()
    tasks = session.query(Task).all()
    session.close()
    return tasks

def add_task(text):
    session = Session()
    new_task = Task(text=text)
    session.add(new_task)
    session.commit()
    task_id = new_task.id
    session.close()
    return task_id

def delete_task(task_id):
    session = Session()
    task = session.query(Task).filter_by(id=task_id).first()
    if task:
        session.delete(task)
        session.commit()
    session.close()

def update_task_check(task_id, check):
    session = Session()
    task = session.query(Task).filter_by(id=task_id).first()
    if task:
        task.check = check
        session.commit()
    session.close()

def add_inner_task(parent_task_id, text):
    session = Session()
    parent_task = session.query(Task).filter_by(id=parent_task_id).first()
    if parent_task:
        new_inner_task = InnerTask(text=text, parent_task=parent_task)
        session.add(new_inner_task)
        session.commit()
        inner_task_id = new_inner_task.id
        session.close()
        return inner_task_id
    session.close()
    return None

def delete_inner_task(inner_task_id):
    session = Session()
    inner_task = session.query(InnerTask).filter_by(id=inner_task_id).first()
    if inner_task:
        session.delete(inner_task)
        session.commit()
    session.close()

def update_inner_task_check(inner_task_id, check):
    session = Session()
    inner_task = session.query(InnerTask).filter_by(id=inner_task_id).first()
    if inner_task:
        inner_task.check = check
        session.commit()
    session.close()

def delete_all_tasks():
    session = Session()
    session.query(Task).delete()
    session.commit()
    session.close()

def get_inner_tasks(parent_task_id):
    session = Session()
    inner_tasks = session.query(InnerTask).filter_by(parent_task_id=parent_task_id).all()
    session.close()
    return inner_tasks