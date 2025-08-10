import React from 'react';
import { Message } from '../types/chat';
import { LoadingAnimation } from './LoadingAnimation';
import { ActionResult } from './ActionResult';

interface ChatMessageProps {
  message: Message;
  isLoading?: boolean;
}

export const ChatMessage: React.FC<ChatMessageProps> = ({ message, isLoading = false }) => {
  return (
    <div className={`message ${message.sender}`}>
      <span className="message-content">
        {message.text}
        {message.actionResult && <ActionResult actionResult={message.actionResult} />}
      </span>
    </div>
  );
}; 