from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.todo import TodoCreate
from app.services.todo_services import (
    create_todo,
    get_todos,
    get_todo_by_id,
    delete_todo,
    change_todo
)
from app.db.database import get_db

router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)


@router.post("/")
def add_todo(
    todo: TodoCreate,
    db: Session = Depends(get_db)
):
    return create_todo(db, todo.title)


@router.get("/")
def read_todos(
    db: Session = Depends(get_db)
):
    return get_todos(db)

@router.get("/{todo_id}")
def read_todo_id(
    todo_id: int,
    db: Session = Depends(get_db)
):
    todo = get_todo_by_id(db, todo_id)

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todo

@router.put("/{todo_id}")
def update_todo(
    todo_id:int,
    new_title:str,
    db:Session=Depends(get_db)
):
    result = change_todo(db, todo_id, new_title)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return result


@router.delete("/{todo_id}")
def remove_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    result = delete_todo(db, todo_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return result