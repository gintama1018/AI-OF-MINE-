const { app, BrowserWindow, ipcMain, Tray, Menu, dialog, globalShortcut } = require('electron');
const path = require('path');
const axios = require('axios');

let mainWindow;
let tray;
const PYTHON_SERVER = 'http://127.0.0.1:5000';  // Changed from localhost to 127.0.0.1

// Create transparent, always-on-top window for desktop mate
function createWindow() {
    mainWindow = new BrowserWindow({
        width: 400,
        height: 500,
        transparent: false,  // Changed to false for debugging
        frame: true,         // Changed to true for debugging
        alwaysOnTop: true,
        skipTaskbar: false,
        resizable: true,     // Changed to true for debugging
        backgroundColor: '#1a1a2e',  // Dark background
        webPreferences: {
            nodeIntegration: true,
            contextIsolation: false
        }
    });

    mainWindow.loadFile('index.html');
    
    // Position at bottom-right corner
    const { screen } = require('electron');
    const primaryDisplay = screen.getPrimaryDisplay();
    const { width, height } = primaryDisplay.workAreaSize;
    mainWindow.setPosition(width - 320, height - 420);

    // Make window click-through when not interacting
    mainWindow.setIgnoreMouseEvents(false);

    mainWindow.on('closed', () => {
        mainWindow = null;
    });

    // Dev tools for debugging
    mainWindow.webContents.openDevTools({ mode: 'detach' });
    
    // Log when loaded
    mainWindow.webContents.on('did-finish-load', () => {
        console.log('✅ Desktop Mate window loaded!');
    });
    
    mainWindow.webContents.on('did-fail-load', (event, errorCode, errorDescription) => {
        console.log('❌ Failed to load:', errorDescription);
    });
}

// Create system tray
function createTray() {
    // Create a simple native image if icon doesn't exist
    const iconPath = path.join(__dirname, 'assets', 'icon.png');
    const fs = require('fs');
    
    // Check if icon exists, if not, use nativeImage to create one
    let trayIcon;
    if (fs.existsSync(iconPath)) {
        trayIcon = iconPath;
    } else {
        // Create a simple colored icon using nativeImage
        const { nativeImage } = require('electron');
        trayIcon = nativeImage.createEmpty();
    }
    
    try {
        tray = new Tray(iconPath);
    } catch (error) {
        console.log('⚠️ Could not create tray icon, continuing without it...');
        // Don't create tray if icon fails
        return;
    }
    
    const contextMenu = Menu.buildFromTemplate([
        { 
            label: '🎵 Play Music', 
            click: () => sendToRenderer('quick-action', 'play-music') 
        },
        { 
            label: '💬 WhatsApp', 
            click: () => sendToRenderer('quick-action', 'whatsapp') 
        },
        { 
            label: '📁 File Search', 
            click: () => sendToRenderer('quick-action', 'file-search') 
        },
        { 
            label: '💻 Code Execute', 
            click: () => sendToRenderer('quick-action', 'code-execute') 
        },
        { type: 'separator' },
        { 
            label: '⚙️ Settings', 
            click: () => sendToRenderer('open-settings') 
        },
        { 
            label: '❌ Exit', 
            click: () => {
                app.quit();
            } 
        }
    ]);
    
    if (tray) {
        tray.setToolTip('ANANYA AI Assistant');
        tray.setContextMenu(contextMenu);
        
        // Double-click to show/hide
        tray.on('double-click', () => {
            if (mainWindow.isVisible()) {
                mainWindow.hide();
            } else {
                mainWindow.show();
            }
        });
    }
}

function sendToRenderer(channel, data) {
    if (mainWindow) {
        mainWindow.webContents.send(channel, data);
    }
}

// IPC Handlers - Connect to Python Backend
ipcMain.handle('api-call', async (event, endpoint, method = 'GET', data = null) => {
    try {
        const config = {
            method: method,
            url: `${PYTHON_SERVER}${endpoint}`,
            headers: { 'Content-Type': 'application/json' }
        };
        
        if (data && method === 'POST') {
            config.data = data;
        }
        
        const response = await axios(config);
        return { success: true, data: response.data };
    } catch (error) {
        console.error('API Error:', error);
        return { 
            success: false, 
            error: error.message,
            details: error.response?.data || null
        };
    }
});

// Voice control handler
ipcMain.handle('voice-command', async (event, command) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/voice`, {
            command: command
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// System stats
ipcMain.handle('get-stats', async () => {
    try {
        const response = await axios.get(`${PYTHON_SERVER}/api/stats`);
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// Music controls
ipcMain.handle('music-control', async (event, action, query = '') => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/music`, {
            action: action,
            query: query
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// WhatsApp messaging
ipcMain.handle('whatsapp-send', async (event, contact, message) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/whatsapp`, {
            contact: contact,
            message: message
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// File operations
ipcMain.handle('file-operation', async (event, operation, params) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/files`, {
            operation: operation,
            ...params
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// Code execution
ipcMain.handle('execute-code', async (event, code, language) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/code/execute`, {
            code: code,
            language: language
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// System controls
ipcMain.handle('system-control', async (event, action) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/system`, {
            action: action
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// AI Chat
ipcMain.handle('ai-chat', async (event, message) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/ai/chat`, {
            message: message
        });
        return { success: true, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// App Launch
ipcMain.handle('app-launch', async (event, appName) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/app/launch`, {
            app: appName
        });
        return { success: response.data.success, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// App Close
ipcMain.handle('app-close', async (event, appName) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/app/close`, {
            app: appName
        });
        return { success: response.data.success, data: response.data };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// Volume Control
ipcMain.handle('volume-control', async (event, action, amount = 10) => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/system/volume`, {
            action: action,
            amount: amount
        });
        return { success: response.data.success };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// Screenshot
ipcMain.handle('screenshot', async () => {
    try {
        const response = await axios.post(`${PYTHON_SERVER}/api/system/screenshot`, {});
        return { success: true, path: response.data.path };
    } catch (error) {
        return { success: false, error: error.message };
    }
});

// Global shortcuts
function registerShortcuts() {
    // Ctrl+Shift+A to toggle window
    globalShortcut.register('CommandOrControl+Shift+A', () => {
        if (mainWindow.isVisible()) {
            mainWindow.hide();
        } else {
            mainWindow.show();
            mainWindow.focus();
        }
    });

    // Ctrl+Shift+V for voice activation
    globalShortcut.register('CommandOrControl+Shift+V', () => {
        sendToRenderer('activate-voice');
    });
}

app.whenReady().then(() => {
    createWindow();
    createTray();
    registerShortcuts();
});

app.on('window-all-closed', () => {
    if (process.platform !== 'darwin') {
        app.quit();
    }
});

app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) {
        createWindow();
    }
});

app.on('will-quit', () => {
    globalShortcut.unregisterAll();
});
