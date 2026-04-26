from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: str | None = None

class Task(BaseModel):
    id: int
    is_done: bool

    class Config:
        from_attributes = True
