import '../styles/ChatHeader.css'

function ChatHeader() {
  return (
    <div className="chat-header">
      <div className="header-content">
        <div className="ai-badge">AI</div>
        <div className="header-text">
          <h1>Chatbot con IA</h1>
          <p className="subtitle">Powered by Google Gemini</p>
        </div>
      </div>
    </div>
  )
}

export default ChatHeader
