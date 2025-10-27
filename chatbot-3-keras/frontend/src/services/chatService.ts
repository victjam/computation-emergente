import {
  ChatResponse,
  ModelInfo,
  HealthCheckResponse,
} from '../types/chat.types';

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

  async getModelInfo(): Promise<ModelInfo> {
    try {
      const response = await fetch(`${API_URL}/model/info`);

      if (!response.ok) {
        throw new Error(`Error HTTP: ${response.status}`);
      }

      const data: ModelInfo = await response.json();
      return data;
    } catch (error) {
      console.error('Error al obtener información del modelo:', error);
      throw error;
    }
  }

  async healthCheck(): Promise<HealthCheckResponse> {
    try {
      const response = await fetch(`${API_URL}/`);

      if (!response.ok) {
        throw new Error(`Error HTTP: ${response.status}`);
      }

      const data: HealthCheckResponse = await response.json();
      return data;
    } catch (error) {
      console.error('Error en health check:', error);
      throw error;
    }
  }
}

export default new ChatService();
