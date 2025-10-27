from fastapi import APIRouter
from models.chat_models import Message, ChatResponse
from controllers.chat_controller import ChatController

router = APIRouter()
chat_controller = ChatController()

@router.get("/")
async def root():
    return chat_controller.health_check()

@router.post("/chat", response_model=ChatResponse)
async def chat(message: Message):
    return chat_controller.process_message(message)

@router.get("/rules")
async def get_rules():
    return chat_controller.get_rules_info()

@router.get("/conversations")
async def get_conversations(limit: int = None):
    return chat_controller.get_conversations(limit)

@router.get("/conversations/stats")
async def get_conversation_stats():
    return chat_controller.get_conversation_stats()
