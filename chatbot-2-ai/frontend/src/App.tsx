import { useState } from 'react';
import { Message, ConversationMessage } from './types/chat.types';
import ChatHeader from './components/ChatHeader';
import MessageList from './components/MessageList';
import ChatInput from './components/ChatInput';
import chatService from './services/chatService';
import './styles/App.css';

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      text: '¡Hola! Soy un chatbot potenciado con IA usando Google Gemini. Puedo ayudarte con preguntas, conversaciones y mucho más. ¿En qué puedo ayudarte?',
      sender: 'bot',
      timestamp: new Date(),
      model: 'gemini-pro',
    },
  ]);
  const [isLoading, setIsLoading] = useState<boolean>(false);

  const buildConversationHistory = (): ConversationMessage[] => {
    return messages
      .filter((msg) => !msg.isError && msg !== messages[0])
      .map((msg) => ({
        role: msg.sender === 'user' ? 'user' : 'model',
        content: msg.text,
      })) as ConversationMessage[];
  };

  const handleSendMessage = async (messageText: string): Promise<void> => {
    const userMessage: Message = {
      text: messageText,
      sender: 'user',
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      const conversationHistory = buildConversationHistory();

      const data = await chatService.sendMessageWithContext({
        message: messageText,
        conversation_history:
          conversationHistory.length > 0 ? conversationHistory : undefined,
      });

      const botMessage: Message = {
        text: data.response,
        sender: 'bot',
        timestamp: new Date(),
        model: data.model,
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      const errorMessage: Message = {
        text:
          error instanceof Error
            ? `Error: ${error.message}`
            : 'Lo siento, hubo un error al conectar con el servidor. Por favor, verifica que el backend esté funcionando.',
        sender: 'bot',
        timestamp: new Date(),
        isError: true,
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app">
      <div className="chat-container">
        <ChatHeader />
        <MessageList messages={messages} isLoading={isLoading} />
        <ChatInput onSendMessage={handleSendMessage} isLoading={isLoading} />
      </div>
    </div>
  );
}

export default App;
