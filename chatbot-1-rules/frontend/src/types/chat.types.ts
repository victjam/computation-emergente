export interface Message {
  text: string;
  sender: 'user' | 'bot';
  timestamp: Date;
  matchedRule?: string;
  isError?: boolean;
}

export interface ChatResponse {
  response: string;
  matched_rule?: string;
}
