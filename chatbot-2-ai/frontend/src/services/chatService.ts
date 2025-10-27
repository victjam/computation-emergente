import { ChatResponse, ChatRequest } from '../types/chat.types';

const API_URL = 'http://127.0.0.1:8002';

class ChatService {
  async sendMessage(message: string): Promise<ChatResponse> {
    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: message }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `Error HTTP: ${response.status}`);
      }

      const data: ChatResponse = await response.json();
      return data;
    } catch (error) {
      console.error('Error al enviar mensaje:', error);
      throw error;
    }
  }

  async sendMessageWithContext(
    chatRequest: ChatRequest
  ): Promise<ChatResponse> {
    try {
      const response = await fetch(`${API_URL}/chat/context`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(chatRequest),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `Error HTTP: ${response.status}`);
      }

      const data: ChatResponse = await response.json();
      return data;
    } catch (error) {
      console.error('Error al enviar mensaje con contexto:', error);
      throw error;
    }
  }
}

export default new ChatService();
