import React from 'react';
import { useTheme } from './contexts/ThemeContext';
import { useChat } from './hooks/useChat';
import { ChatMessage } from './components/ChatMessage';
import { ChatInput } from './components/ChatInput';
import { ThemeToggle } from './components/ThemeToggle';
import { PredefinedQuestions } from './components/PredefinedQuestions';
import { PREDEFINED_QUESTIONS } from './constants/questions';
import './themes.css';
import { LoadingAnimation } from './components/LoadingAnimation';

const App: React.FC = () => {
  const { theme } = useTheme();
  const { messages, isLoading, sendMessage, clearChat } = useChat();

  const handleQuestionClick = (question: string) => {
    sendMessage(question);
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <h1 className="chat-title">E-commerce Support</h1>
        <div className="header-controls">
          <ThemeToggle />
          <button onClick={clearChat} className="clear-chat-button">
            Clear Chat
          </button>
        </div>
      </div>

      <div className="chat-messages">
        {messages.length === 0 ? (
          <div className="empty-state">
            <div className="empty-state-text">
              Start a conversation with Stan! He remembers everything you discuss and can help with refunds, order tracking, and more.
            </div>
            <PredefinedQuestions 
              questions={PREDEFINED_QUESTIONS}
              onQuestionClick={handleQuestionClick}
            />
          </div>
        ) : (
          <>
            {messages.map((msg, i) => (
              <>
                {isLoading && i === messages.length - 1 ? (
                  <LoadingAnimation />
                ) : (
                  <ChatMessage 
                    key={i} 
                    message={msg}
                    isLoading={isLoading && i === messages.length - 1}
                  />
                )
                }
              </>
            ))}
          </>
        )}
      </div>

      <ChatInput 
        onSendMessage={sendMessage}
        disabled={isLoading}
      />
    </div>
  );
};

export default App;