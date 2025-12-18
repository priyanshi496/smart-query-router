# main.py
from fastapi import FastAPI, HTTPException
from models import ChatRequest, ChatResponse, StoredMessage
from database import SessionLocal
import database_models
from langchain_setup import generate_response_for_user
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from typing import List

load_dotenv()

app = FastAPI(title="Chatbot API", description="FastAPI + LangChain chatbot with Postgres memory")

def init_db():
    db =  SessionLocal()
    try:
        # Nothing to seed by default; tables created with create_tables.py
        pass
    finally:
        db.close()

init_db()

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    """
    Receives a user message, saves it, calls the LLM (with history), saves bot reply, returns reply.
    """
    db: Session = SessionLocal()
    try:
        # Save user message
        user_msg = database_models.ChatMessage(
            user_id=req.user_id,
            role="user",
            content=req.message
        )
        db.add(user_msg)
        db.commit()
        db.refresh(user_msg)

        # Generate bot response (loads history inside)
        try:
            bot_reply = generate_response_for_user(req.user_id, req.message)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"LLM error: {str(e)}")

        # Save bot reply
        bot_msg = database_models.ChatMessage(
            user_id=req.user_id,
            role="bot",
            content=bot_reply
        )
        db.add(bot_msg)
        db.commit()
        db.refresh(bot_msg)

        return ChatResponse(user_id=req.user_id, reply=bot_reply, meta={"bot_message_id": bot_msg.id})
    finally:
        db.close()

@app.get("/memory/{user_id}", response_model=List[StoredMessage])
def get_memory(user_id: str, limit: int = 50):
    """
    Returns stored chat history for user, most recent first (limit controls how many).
    """
    db: Session = SessionLocal()
    try:
        rows = (db.query(database_models.ChatMessage)
                  .filter(database_models.ChatMessage.user_id == user_id)
                  .order_by(database_models.ChatMessage.created_at.desc())
                  .limit(limit)
                  .all())
        result = []
        for r in rows:
            result.append(StoredMessage(
                id=r.id,
                user_id=r.user_id,
                role=r.role,
                content=r.content,
                created_at=r.created_at
            ))
        return result
    finally:
        db.close()
