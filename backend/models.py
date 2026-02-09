from pydantic import BaseModel
from typing import List, Optional

class ChatMessage(BaseModel):
    user_id: str
    role: str            # "user" or "bot" or "system"
    text: str
    timestamp: Optional[str] = None  # ISO string optional

class ChatRequest(BaseModel):
    user_id: str
    message: str

class ChatResponse(BaseModel):
    reply: str
    source_context: Optional[List[str]] = None  # retrieved memory snippets
