import { useState } from 'react';
import { Message } from './types/chat.types';
import ChatHeader from './components/ChatHeader';
import MessageList from './components/MessageList';
import ChatInput from './components/ChatInput';
import chatService from './services/chatService';
import './styles/App.css';

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      text: '¡Hola! Soy un chatbot basado en reglas. ¿En qué puedo ayudarte?',
      sender: 'bot',
      timestamp: new Date(),
    },
  ]);
  const [isLoading, setIsLoading] = useState<boolean>(false);

  const handleSendMessage = async (messageText: string): Promise<void> => {
    const userMessage: Message = {
      text: messageText,
      sender: 'user',
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      const data = await chatService.sendMessage(messageText);

      const botMessage: Message = {
        text: data.response,
        sender: 'bot',
        timestamp: new Date(),
        matchedRule: data.matched_rule,
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      const errorMessage: Message = {
        text: 'Lo siento, hubo un error al conectar con el servidor. Por favor, verifica que el backend esté funcionando.',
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
