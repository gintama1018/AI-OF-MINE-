import { create } from 'zustand';

type JarvisState = 'idle' | 'listening' | 'processing' | 'speaking' | 'error';
type ConnectionStatus = 'connected' | 'disconnected' | 'connecting';

interface ConversationMessage {
  id: string;
  type: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

interface JarvisStore {
  state: JarvisState;
  connectionStatus: ConnectionStatus;
  conversation: ConversationMessage[];
  
  setState: (state: JarvisState) => void;
  setConnectionStatus: (status: ConnectionStatus) => void;
  addMessage: (message: ConversationMessage) => void;
  clearConversation: () => void;
}

export const useJarvisStore = create<JarvisStore>((set) => ({
  state: 'idle',
  connectionStatus: 'disconnected',
  conversation: [],
  
  setState: (state) => set({ state }),
  setConnectionStatus: (status) => set({ connectionStatus: status }),
  addMessage: (message) => set((state) => ({ 
    conversation: [...state.conversation, message] 
  })),
  clearConversation: () => set({ conversation: [] }),
}));
