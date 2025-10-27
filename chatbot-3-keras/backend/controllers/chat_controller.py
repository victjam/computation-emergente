from models.chat_models import Message, ChatResponse, ModelInfo
from services.keras_service import KerasService
from fastapi import HTTPException

class ChatController:

    def __init__(self):
        try:
            self.keras_service = KerasService()
        except Exception as e:
            print(f"Error al inicializar el modelo de Keras: {str(e)}")
            print("Asegurate de haber ejecutado train_model.py primero")
            raise

    def process_message(self, message: Message) -> ChatResponse:
        try:
            user_message = message.text.strip()

            if not user_message:
                raise HTTPException(status_code=400, detail="El mensaje no puede estar vacio")

            response_text, intent, confidence = self.keras_service.get_response(user_message)

            return ChatResponse(
                response=response_text,
                intent=intent,
                confidence=round(confidence, 4)
            )

        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al procesar el mensaje: {str(e)}")

    def get_model_info(self) -> ModelInfo:
        try:
            info = self.keras_service.get_model_info()
            return ModelInfo(**info)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al obtener informacion del modelo: {str(e)}")

    def health_check(self) -> dict:
        return {
            "message": "Keras Chatbot API",
            "status": "running",
            "version": "3.0.0",
            "model": "Neural Network (TensorFlow/Keras)"
        }
