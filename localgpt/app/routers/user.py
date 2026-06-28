from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import session_local
from .. import models, auth     

from ..auth import create_user, authenticate_user

from ..utils.security import (create_access_token, verify_password, hash_password)

router = APIRouter()

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
def signup(username: str, email: str, password: str, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter((models.User.username == username) | (models.User.email == email)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username or email already registered")
    user = create_user(db, username, email, password)
    return {"message": "User created successfully", "user_id": user.id}


@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    user = authenticate_user(db, email, password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    access_token = create_access_token(data={"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}


