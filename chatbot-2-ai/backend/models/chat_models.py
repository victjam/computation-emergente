from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class Message(BaseModel):
    text: str = Field(..., min_length=1, description="Texto del mensaje")

class ChatResponse(BaseModel):
    response: str = Field(..., description="Respuesta generada por el chatbot")
    model: str = Field(..., description="Modelo utilizado para generar la respuesta")
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ConversationMessage(BaseModel):
    role: str = Field(..., description="Rol del mensaje: user o model")
    content: str = Field(..., description="Contenido del mensaje")

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="Mensaje del usuario")
    conversation_history: Optional[List[ConversationMessage]] = Field(
        default=None,
        description="Historial de conversación opcional"
    )
