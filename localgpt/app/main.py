

from fastapi import FastAPI
from .database import engine
from .models import Base

from .routers import user

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)

@app.get('/')
def home():
    return{"message":"fast api  running"}