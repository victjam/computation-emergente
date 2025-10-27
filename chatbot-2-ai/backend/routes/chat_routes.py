from fastapi import APIRouter
from models.chat_models import Message, ChatResponse, ChatRequest
from controllers.chat_controller import ChatController

router = APIRouter()
chat_controller = ChatController()

@router.get("/")
async def root():
    return chat_controller.health_check()

@router.post("/chat", response_model=ChatResponse)
async def chat(message: Message):
    return chat_controller.process_message(message)

@router.post("/chat/context", response_model=ChatResponse)
async def chat_with_context(chat_request: ChatRequest):
    return chat_controller.process_chat_with_context(chat_request)
