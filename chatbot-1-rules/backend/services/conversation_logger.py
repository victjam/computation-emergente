import json
import os
from datetime import datetime
from typing import List, Dict

class ConversationLogger:

    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        self.conversations_file = os.path.join(data_dir, 'conversations.json')
        os.makedirs(data_dir, exist_ok=True)

        if not os.path.exists(self.conversations_file):
            self._initialize_file()

    def _initialize_file(self):
        with open(self.conversations_file, 'w', encoding='utf-8') as f:
            json.dump([], f, ensure_ascii=False, indent=2)

    def log_conversation(self, user_message: str, bot_response: str, matched_rule: str) -> None:
        conversation = {
            "timestamp": datetime.now().isoformat(),
            "user_message": user_message,
            "bot_response": bot_response,
            "matched_rule": matched_rule
        }

        conversations = self._read_conversations()
        conversations.append(conversation)
        self._write_conversations(conversations)

    def _read_conversations(self) -> List[Dict]:
        try:
            with open(self.conversations_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _write_conversations(self, conversations: List[Dict]) -> None:
        with open(self.conversations_file, 'w', encoding='utf-8') as f:
            json.dump(conversations, f, ensure_ascii=False, indent=2)

    def get_all_conversations(self) -> List[Dict]:
        return self._read_conversations()

    def get_recent_conversations(self, limit: int = 10) -> List[Dict]:
        conversations = self._read_conversations()
        return conversations[-limit:] if conversations else []

    def get_stats(self) -> Dict:
        conversations = self._read_conversations()

        rule_counts = {}
        for conv in conversations:
            rule = conv.get('matched_rule', 'unknown')
            rule_counts[rule] = rule_counts.get(rule, 0) + 1

        return {
            "total_conversations": len(conversations),
            "rule_usage": rule_counts,
            "first_conversation": conversations[0]['timestamp'] if conversations else None,
            "last_conversation": conversations[-1]['timestamp'] if conversations else None
        }

    def clear_conversations(self) -> None:
        self._initialize_file()
