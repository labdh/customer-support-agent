import { useState, useCallback } from 'react';
import { Message } from '../types/chat';
import { ApiService } from '../services/api';
import { SessionService } from '../services/session';

export const useChat = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string>(SessionService.getSessionId());

  const sendMessage = useCallback(async (messageText: string) => {
    if (!messageText.trim()) return;

    const userMsg: Message = { sender: 'user', text: messageText };
    setMessages(prevMessages => [...prevMessages, userMsg, { sender: 'agent', text: '' }]);
    setIsLoading(true);

    try {
      const res = await ApiService.sendMessage({ 
        message: messageText,
        session_id: sessionId
      });
      
      setMessages(msgs => {
        const updatedMsgs = [...msgs];
        if (updatedMsgs.length > 0) {
          updatedMsgs[updatedMsgs.length - 1] = {
            ...updatedMsgs[updatedMsgs.length - 1],
            text: updatedMsgs[updatedMsgs.length - 1].text + res.reply,
            actionResult: res.action_triggered
          };
        }
        return updatedMsgs;
      });
    } catch (error) {
      console.error('Error sending message:', error);
      setMessages(msgs => {
        const updatedMsgs = [...msgs];
        if (updatedMsgs.length > 0) {
          updatedMsgs[updatedMsgs.length - 1] = {
            ...updatedMsgs[updatedMsgs.length - 1],
            text: updatedMsgs[updatedMsgs.length - 1].text + 'Sorry, something went wrong.'
          };
        }
        return updatedMsgs;
      });
    } finally {
      setIsLoading(false);
    }
  }, [sessionId]);

  const clearChat = useCallback(async () => {
    try {
      await ApiService.clearConversation(sessionId);
      setMessages([]);
      const newSessionId = SessionService.resetSession();
      setSessionId(newSessionId);
    } catch (error) {
      console.error('Error clearing chat:', error);
    }
  }, [sessionId]);

  return {
    messages,
    isLoading,
    sendMessage,
    clearChat
  };
}; 