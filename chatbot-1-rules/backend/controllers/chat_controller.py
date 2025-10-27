from models.chat_models import Message, ChatResponse
from services.rule_service import RuleService
from services.conversation_logger import ConversationLogger

class ChatController:

    def __init__(self):
        self.rule_service = RuleService()
        self.conversation_logger = ConversationLogger()

    def process_message(self, message: Message) -> ChatResponse:
        user_message = message.text.strip()

        if not user_message:
            return ChatResponse(
                response="Por favor, escribe algo para que pueda responderte.",
                matched_rule="empty"
            )

        response, rule_name = self.rule_service.find_matching_rule(user_message)

        if response:
            chat_response = ChatResponse(response=response, matched_rule=rule_name)
        else:
            default_response = self.rule_service.get_default_response()
            chat_response = ChatResponse(response=default_response, matched_rule="default")

        self.conversation_logger.log_conversation(
            user_message=user_message,
            bot_response=chat_response.response,
            matched_rule=chat_response.matched_rule
        )

        return chat_response

    def get_rules_info(self) -> dict:
        return self.rule_service.get_rules_info()

    def get_conversations(self, limit: int = None) -> dict:
        if limit:
            conversations = self.conversation_logger.get_recent_conversations(limit)
        else:
            conversations = self.conversation_logger.get_all_conversations()

        return {
            "total": len(conversations),
            "conversations": conversations
        }

    def get_conversation_stats(self) -> dict:
        return self.conversation_logger.get_stats()

    def health_check(self) -> dict:
        return {
            "message": "Rule-Based Chatbot API",
            "status": "running",
            "version": "1.0.0"
        }
