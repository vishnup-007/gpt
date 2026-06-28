from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..auth import get_current_user
from .. import models
from ..database import get_db
from ..services.ollama_service import generate_response

router = APIRouter(
    prefix="/chat",
    tags=["chat"]
)

@router.post("/session")
def create_chat_session(title: str, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    session = models.ChatSession(title=title, user_id=current_user.id)
    db.add(session) 
    db.commit()
    db.refresh(session)
    return {"user_id": current_user.id, "session_id": session.id, "title": title}

@router.post("/message")
def send_message(session_id: int, message: str,db :Session= Depends(get_db), current_user: models.User = Depends(get_current_user)):

    session =  db.query(models.ChatSession).filter(models.ChatSession.id == session_id, models.ChatSession.user_id == current_user.id).first()
    if not session:
        raise HTTPException(status_code=400, detail="Session not found or access denied")
    message =models.Message(session_id=session_id, role="user", content=message)
    db.add(message)
    db.commit()
    db.refresh(message)

    history = db.query(models.Message).filter(models.Message.session_id == session_id).order_by(models.Message.id).all()
    messages = []
    for message in history:
        messages.append({"role": message.role, "content": message.content})

    assistant_response = generate_response(messages)

    assistant_message = models.Message(session_id=session_id, role="assistant", content=assistant_response)

    db.add(assistant_message)
    db.commit()
    return {
    "session_id": session_id,
    "user_id": current_user.id,
    "message": {
        "id": message.id,
        "role": message.role,
        "content": message.content,
        "timestamp": message.timestamp
    },
    "assistant_message": {
        "id": assistant_message.id,
        "role": assistant_message.role,
        "content": assistant_message.content,
        "timestamp": assistant_message.timestamp
    }
}