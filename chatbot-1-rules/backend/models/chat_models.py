from pydantic import BaseModel
from typing import Optional

class Message(BaseModel):
    text: str

class ChatResponse(BaseModel):
    response: str
    matched_rule: Optional[str] = None
