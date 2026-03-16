from fastapi import APIRouter,Depends
from fastapi import HTTPException
from app.schemas import CreateTodo,TodoResponse,UpdateTodo
from app.database import get_db
from sqlalchemy.orm import Session
from app.models import Todo


router=APIRouter()

@router.post("/todos",response_model=TodoResponse)
def create_todo(todo:CreateTodo,db:Session=Depends(get_db)):
    new_todo=Todo(
        title=todo.title
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)

    return new_todo


@router.get("/todos",response_model=list[TodoResponse])
def get_todos(db:Session=Depends(get_db)):
    return db.query(Todo).all()


@router.get("/todos/{id}",response_model=TodoResponse)
def get_todo(id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    
    return todo



@router.put("/todos/{id}",response_model=TodoResponse)
def update_todo(id:int,todo:UpdateTodo,db:Session=Depends(get_db)):
    todo_db=db.query(Todo).filter(Todo.id==id).first()

    if not todo_db:
        raise HTTPException(status_code=404,detail="Todo not found")
    
    todo_db.title=todo.title
    todo_db.completed=todo.completed

    db.commit()
    db.refresh(todo)

    return todo


@router.delete("/todos/{id}")

def delete_todo(id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==id).first()

    if not todo:
        raise HTTPException(status_code=404,detail="todo not found")
    
    db.delete(todo)
    db.commit()
    return {
        "message":"deleted successfully"
    }