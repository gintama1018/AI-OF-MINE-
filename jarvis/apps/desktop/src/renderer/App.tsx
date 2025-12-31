import React, { useEffect } from 'react';
import { motion } from 'framer-motion';
import { useJarvisStore } from './store/jarvisStore';
import VoiceOrb from './components/VoiceOrb';
import StatusIndicator from './components/StatusIndicator';
import ConversationPanel from './components/ConversationPanel';
import './App.css';

declare global {
  interface Window {
    electron: {
      sendMessage: (message: any) => void;
      getConfig: (key: string) => Promise<any>;
      setConfig: (key: string, value: any) => void;
      toggleWindow: () => void;
      minimizeToTray: () => void;
      on: (channel: string, callback: (...args: any[]) => void) => void;
      off: (channel: string, callback: (...args: any[]) => void) => void;
    };
  }
}

function App() {
  const { state, connectionStatus, setConnectionStatus, setState } = useJarvisStore();

  useEffect(() => {
    // Listen for connection status
    window.electron.on('connection-status', (status: string) => {
      setConnectionStatus(status as any);
    });

    // Listen for state changes
    window.electron.on('state-change', (data: any) => {
      setState(data.state);
    });

    return () => {
      // Cleanup listeners
    };
  }, []);

  return (
    <div className="app-container">
      {/* Header */}
      <div className="header">
        <div className="flex items-center justify-between">
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
            JARVIS
          </h1>
          <StatusIndicator status={connectionStatus} state={state} />
        </div>
      </div>

      {/* Main Content */}
      <div className="main-content">
        {/* Voice Orb */}
        <div className="orb-container">
          <VoiceOrb state={state} />
        </div>

        {/* Conversation Panel */}
        <ConversationPanel />
      </div>

      {/* Footer */}
      <div className="footer">
        <button
          onClick={() => window.electron.minimizeToTray()}
          className="btn-minimize"
        >
          Minimize to Tray
        </button>
      </div>
    </div>
  );
}

export default App;
