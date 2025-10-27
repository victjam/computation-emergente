from models.chat_models import Message, ChatResponse, ChatRequest
from services.gemini_service import GeminiService
from fastapi import HTTPException

class ChatController:

    def __init__(self):
        self.gemini_service = GeminiService()

    def process_message(self, message: Message) -> ChatResponse:
        try:
            user_message = message.text.strip()

            if not user_message:
                raise HTTPException(status_code=400, detail="El mensaje no puede estar vacio")

            response_text = self.gemini_service.generate_response(user_message)

            return ChatResponse(
                response=response_text,
                model=self.gemini_service.get_model_name()
            )

        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al procesar el mensaje: {str(e)}")

    def process_chat_with_context(self, chat_request: ChatRequest) -> ChatResponse:
        try:
            user_message = chat_request.message.strip()

            if not user_message:
                raise HTTPException(status_code=400, detail="El mensaje no puede estar vacio")

            response_text = self.gemini_service.generate_response(
                user_message,
                chat_request.conversation_history
            )

            return ChatResponse(
                response=response_text,
                model=self.gemini_service.get_model_name()
            )

        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al procesar el mensaje con contexto: {str(e)}")

    def health_check(self) -> dict:
        return {
            "message": "AI Chatbot API with Gemini",
            "status": "running",
            "version": "2.0.0",
            "model": self.gemini_service.get_model_name()
        }
