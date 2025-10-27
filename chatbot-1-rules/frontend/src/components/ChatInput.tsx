import { useState, FormEvent, ChangeEvent } from 'react'
import '../styles/ChatInput.css'

interface ChatInputProps {
  onSendMessage: (message: string) => void;
  isLoading: boolean;
}

function ChatInput({ onSendMessage, isLoading }: ChatInputProps) {
  const [inputValue, setInputValue] = useState<string>('')

  const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()

    if (!inputValue.trim() || isLoading) return

    onSendMessage(inputValue)
    setInputValue('')
  }

  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
    setInputValue(e.target.value)
  }

  return (
    <form onSubmit={handleSubmit} className="input-container">
      <input
        type="text"
        value={inputValue}
        onChange={handleChange}
        placeholder="Escribe tu mensaje aquí..."
        disabled={isLoading}
        className="message-input"
      />
      <button
        type="submit"
        disabled={isLoading || !inputValue.trim()}
        className="send-button"
      >
        Enviar
      </button>
    </form>
  )
}

export default ChatInput
