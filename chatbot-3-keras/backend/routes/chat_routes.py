from fastapi import APIRouter
from models.chat_models import Message, ChatResponse, ModelInfo
from controllers.chat_controller import ChatController

router = APIRouter()
chat_controller = ChatController()

@router.get("/")
async def root():
    return chat_controller.health_check()

@router.post("/chat", response_model=ChatResponse)
async def chat(message: Message):
    return chat_controller.process_message(message)

@router.get("/model/info", response_model=ModelInfo)
async def get_model_info():
    return chat_controller.get_model_info()

@router.get("/health")
async def health():
    return {"status": "healthy"}
