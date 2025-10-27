import '../styles/ChatHeader.css';

function ChatHeader() {
  return (
    <div className="chat-header">
      <div className="header-content">
        <div className="nn-badge">NN</div>
        <div className="header-text">
          <h1>KerasBot</h1>
          <p className="subtitle">
            Powered by Neural Networks (TensorFlow/Keras)
          </p>
        </div>
      </div>
    </div>
  );
}

export default ChatHeader;
