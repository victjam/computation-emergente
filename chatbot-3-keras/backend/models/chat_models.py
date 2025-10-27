from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class Message(BaseModel):
    text: str = Field(..., min_length=1, description="Texto del mensaje")

class ChatResponse(BaseModel):
    response: str = Field(..., description="Respuesta generada por el chatbot")
    intent: str = Field(..., description="Intención detectada")
    confidence: float = Field(..., description="Confianza de la predicción (0-1)")
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ModelInfo(BaseModel):
    name: str
    type: str
    vocabulary_size: int
    num_intents: int
    status: str
