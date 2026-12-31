from pydantic import BaseModel

class TaskSchema(BaseModel):
    title:str
    description:str
    is_complete:bool=False

class TaskUpdateSchema(BaseModel):
    title:str | None = None
    description:str | None = None
    is_complete:bool | None = None

class TaskResponseModel(BaseModel):
    id:int
    title:str
    description:str
    is_complete:bool
