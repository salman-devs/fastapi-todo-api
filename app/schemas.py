from pydantic import BaseModel



class CreateTodo(BaseModel):
    title:str


class TodoResponse(BaseModel):
    id:int
    title:str
    completed:bool
    
    class config:
        from_attributes=True
class UpdateTodo(BaseModel):
    title:str
    completed:bool
    