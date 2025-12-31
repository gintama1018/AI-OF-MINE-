/**
 * Preload Script
 * Exposes safe APIs to renderer process
 */

const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('electron', {
  // Send message to backend
  sendMessage: (message) => {
    ipcRenderer.send('send-message', message);
  },

  // Configuration
  getConfig: (key) => {
    return ipcRenderer.invoke('get-config', key);
  },

  setConfig: (key, value) => {
    ipcRenderer.send('set-config', key, value);
  },

  // Window control
  toggleWindow: () => {
    ipcRenderer.send('toggle-window');
  },

  minimizeToTray: () => {
    ipcRenderer.send('minimize-to-tray');
  },

  // Event listeners
  on: (channel, callback) => {
    const validChannels = [
      'connection-status',
      'state-change',
      'voice-input',
      'assistant-response',
      'navigate'
    ];

    if (validChannels.includes(channel)) {
      ipcRenderer.on(channel, (event, ...args) => callback(...args));
    }
  },

  // Remove listeners
  off: (channel, callback) => {
    ipcRenderer.removeListener(channel, callback);
  }
});
