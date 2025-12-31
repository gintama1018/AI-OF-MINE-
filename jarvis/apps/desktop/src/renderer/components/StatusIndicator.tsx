import React from 'react';

interface StatusIndicatorProps {
  status: 'connected' | 'disconnected' | 'connecting';
  state: 'idle' | 'listening' | 'processing' | 'speaking' | 'error';
}

const StatusIndicator: React.FC<StatusIndicatorProps> = ({ status, state }) => {
  const statusColors = {
    connected: 'bg-green-500',
    disconnected: 'bg-red-500',
    connecting: 'bg-yellow-500',
  };

  const stateText = {
    idle: 'Ready',
    listening: 'Listening...',
    processing: 'Thinking...',
    speaking: 'Speaking...',
    error: 'Error',
  };

  return (
    <div className="flex items-center gap-2">
      <div className={`w-2 h-2 rounded-full ${statusColors[status]} animate-pulse`} />
      <span className="text-sm text-gray-400">{stateText[state]}</span>
    </div>
  );
};

export default StatusIndicator;
