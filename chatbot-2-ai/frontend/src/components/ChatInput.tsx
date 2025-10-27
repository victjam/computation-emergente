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
        placeholder="Pregúntame lo que quieras..."
        disabled={isLoading}
        className="message-input"
      />
      <button
        type="submit"
        disabled={isLoading || !inputValue.trim()}
        className="send-button"
      >
        <svg
          width="20"
          height="20"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
        >
          <line x1="22" y1="2" x2="11" y2="13"></line>
          <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
        </svg>
      </button>
    </form>
  )
}

export default ChatInput
