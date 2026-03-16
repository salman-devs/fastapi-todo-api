from fastapi import FastAPI
from app.routers import router
from app.database import Base,engine

app=FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router,prefix="/api/v1",tags=["Todos"])