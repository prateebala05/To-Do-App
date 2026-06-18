from app.models.todo import Todo


def create_todo(db, title):
    todo = Todo(title=title)

    db.add(todo)
    db.commit()
    db.refresh(todo)

    return todo


def get_todos(db):
    return db.query(Todo).all()

def get_todo_by_id(db, todo_id):
    return db.query(Todo).filter(Todo.id == todo_id).first()

def change_todo(db, todo_id, new_title):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        return None

    todo.title = new_title
    db.commit()
    db.refresh(todo)

    return todo

def delete_todo(db, todo_id):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        return None

    db.delete(todo)
    db.commit()

    return {"message": "Todo deleted"}