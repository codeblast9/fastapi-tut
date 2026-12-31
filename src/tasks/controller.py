from src.tasks.dtos import TaskSchema, TaskUpdateSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException

def create_task(body:TaskSchema, db:Session):
    data = body.model_dump()
    new_task = TaskModel(title = data["title"],
                         description = data["description"],
                         is_complete = data["is_complete"])
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def get_task(db:Session):
    task = db.query(TaskModel).all()
    return task

def get_one_task(task_id:int,db=Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="Task Not found")

    return one_task

def update_task(body:TaskUpdateSchema,task_id:int,db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="Task not Found")

    body = body.model_dump(exclude_unset=True)
    for field, value in body.items():
        setattr(one_task,field,value)

    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return one_task

def delete_task(task_id:int,db:Session):
    if not task_id:
        raise HTTPException(404,detail="Task ID Not Found")
    one_task = db.query(TaskModel).get(task_id)

    db.delete(one_task)
    db.commit()

    return None