import google.generativeai as genai
from typing import Optional, List
from config.settings import settings
from models.chat_models import ConversationMessage

class GeminiService:

    def __init__(self):
        genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel(settings.model_name)

        self.generation_config = {
            "temperature": 0.3,
            "max_output_tokens": 150,
            "top_p": 0.8,
            "top_k": 20,
        }

        self.system_prompt = """Eres Orion, un chatbot amigable y util. Responde de manera concisa, clara y conversacional.
        Manten las respuestas cortas (maximo 2-3 oraciones) y enfocate en ser util y amigable.
        Si no sabes algo, admitelo honestamente. Siempre manten un tono conversacional y natural."""

    def generate_response(
        self,
        message: str,
        conversation_history: Optional[List[ConversationMessage]] = None
    ) -> str:
        try:
            full_message = f"{self.system_prompt}\n\nUsuario: {message}"

            if conversation_history:
                chat = self.model.start_chat(history=[
                    {"role": msg.role, "parts": [msg.content]}
                    for msg in conversation_history
                ])
                response = chat.send_message(full_message, generation_config=self.generation_config)
            else:
                response = self.model.generate_content(full_message, generation_config=self.generation_config)

            return response.text.strip()

        except Exception as e:
            return f"Lo siento, no puedo responder en este momento. Error: {str(e)[:50]}..."

    def get_model_name(self) -> str:
        return settings.model_name

    def get_chatbot_info(self) -> dict:
        return {
            "name": "Orion",
            "description": "Chatbot amigable y util",
            "model": self.get_model_name(),
            "max_tokens": self.generation_config.get("max_output_tokens", 150),
            "temperature": self.generation_config.get("temperature", 0.3)
        }
