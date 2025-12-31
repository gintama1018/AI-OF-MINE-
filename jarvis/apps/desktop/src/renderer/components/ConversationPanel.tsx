import React, { useEffect, useRef } from 'react';
import { useJarvisStore } from '../store/jarvisStore';
import { motion } from 'framer-motion';

const ConversationPanel: React.FC = () => {
  const { conversation } = useJarvisStore();
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Auto-scroll to bottom
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [conversation]);

  if (conversation.length === 0) {
    return (
      <div className="conversation-panel empty">
        <div className="text-center text-gray-500">
          <p className="text-lg mb-2">👋 Hello!</p>
          <p className="text-sm">Say "Jarvis" or press Ctrl+Shift+J to start</p>
        </div>
      </div>
    );
  }

  return (
    <div className="conversation-panel" ref={scrollRef}>
      {conversation.map((message) => (
        <motion.div
          key={message.id}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className={`message ${message.type}`}
        >
          <div className="message-content">
            <div className="message-header">
              <span className="message-author">
                {message.type === 'user' ? '👤 You' : '🤖 JARVIS'}
              </span>
              <span className="message-time">
                {new Date(message.timestamp).toLocaleTimeString()}
              </span>
            </div>
            <div className="message-text">{message.content}</div>
          </div>
        </motion.div>
      ))}
    </div>
  );
};

export default ConversationPanel;
