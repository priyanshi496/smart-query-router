# models.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ChatRequest(BaseModel):
    user_id: str
    message: str

class ChatResponse(BaseModel):
    user_id: str
    reply: str
   

class StoredMessage(BaseModel):
    id: int
    user_id: str
    role: str
    content: str
    created_at: datetime
