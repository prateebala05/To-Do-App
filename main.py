from fastapi import FastAPI

from app.api.todo import router
from app.models.todo import Base
from app.db.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API"
)

app.include_router(router) 