from fastapi import FastAPI
from db import Base, engine
from my_project.user.router import router as user_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_router, prefix="/users", tags=["Users"])
