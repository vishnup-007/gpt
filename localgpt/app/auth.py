from sqlalchemy.orm import Session
from . import models

from .utils.security import verify_password, hash_password

def create_user(db: Session, username: str, email: str, password: str):
    hashed_password = hash_password(password)
    db_user = models.User(username=username, email=email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user