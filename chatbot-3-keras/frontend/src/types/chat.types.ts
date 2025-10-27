export interface Message {
  text: string;
  sender: 'user' | 'bot';
  timestamp: Date;
  intent?: string;
  confidence?: number;
  isError?: boolean;
}

export interface ChatResponse {
  response: string;
  intent: string;
  confidence: number;
  timestamp: string;
}

export interface ModelInfo {
  name: string;
  type: string;
  vocabulary_size: number;
  num_intents: number;
  status: string;
}

export interface HealthCheckResponse {
  message: string;
  status: string;
  version: string;
  model: string;
}
