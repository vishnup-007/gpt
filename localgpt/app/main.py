

from fastapi import FastAPI
from .database import engine
from .models import Base

from .routers import user,chat

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(chat.router)

@app.get('/')
def home():
    return{"message":"fast api  running"}