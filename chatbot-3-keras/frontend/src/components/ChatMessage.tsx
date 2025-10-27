import { Message } from '../types/chat.types';
import '../styles/ChatMessage.css';

interface ChatMessageProps {
  message: Message;
}

function ChatMessage({ message }: ChatMessageProps) {
  const formatTime = (date: Date): string => {
    return date.toLocaleTimeString('es-ES', {
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const formatConfidence = (confidence: number): string => {
    return `${(confidence * 100).toFixed(1)}%`;
  };

  return (
    <div
      className={`message ${message.sender} ${message.isError ? 'error' : ''}`}
    >
      <div className="message-content">
        <p>{message.text}</p>
        <div className="message-footer">
          <span className="timestamp">{formatTime(message.timestamp)}</span>
        </div>
      </div>
    </div>
  );
}

export default ChatMessage;
