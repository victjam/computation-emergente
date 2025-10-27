export interface Message {
  text: string;
  sender: 'user' | 'bot';
  timestamp: Date;
  model?: string;
  isError?: boolean;
}

export interface ChatResponse {
  response: string;
  model: string;
  timestamp: string;
}

export interface ConversationMessage {
  role: 'user' | 'model';
  content: string;
}

export interface ChatRequest {
  message: string;
  conversation_history?: ConversationMessage[];
}
