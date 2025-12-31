const { ipcRenderer } = require('electron');

console.log('🚀 Renderer.js starting...');

// DOM Elements
const character = document.getElementById('character');
const characterContainer = document.getElementById('character-container');
const chatBubble = document.getElementById('chat-bubble');
const bubbleText = document.getElementById('bubble-text');
const quickMenu = document.getElementById('quick-menu');
const chatWindow = document.getElementById('chat-window');
const chatMessages = document.getElementById('chat-messages');
const chatInput = document.getElementById('chat-input');
const sendMessage = document.getElementById('send-message');
const voiceVisualizer = document.getElementById('voice-visualizer');
const statusBadge = document.getElementById('status-text');
const statsDisplay = document.getElementById('stats-display');
const cpuStat = document.getElementById('cpu-stat');
const ramStat = document.getElementById('ram-stat');

console.log('✅ DOM Elements loaded:', {
    character: !!character,
    characterContainer: !!characterContainer,
    chatWindow: !!chatWindow
});

// State
let isVoiceActive = false;
let isDragging = false;
let currentState = 'idle'; // idle, talking, listening, working

// Initialize
init();

function init() {
    console.log('🎯 Initializing...');
    setupEventListeners();
    startStatsUpdate();
    showWelcomeMessage();
    console.log('✅ Initialization complete!');
}

function setupEventListeners() {
    // Character click - open chat
    character.addEventListener('click', (e) => {
        if (!isDragging) {
            toggleChat();
        }
    });

    // Right-click - quick menu
    characterContainer.addEventListener('contextmenu', (e) => {
        e.preventDefault();
        showQuickMenu();
    });

    // Close menus when clicking outside
    document.addEventListener('click', (e) => {
        if (!quickMenu.contains(e.target) && !characterContainer.contains(e.target)) {
            hideQuickMenu();
        }
    });

    // Quick menu actions
    document.querySelectorAll('.menu-item').forEach(item => {
        item.addEventListener('click', () => {
            const action = item.dataset.action;
            handleQuickAction(action);
            hideQuickMenu();
        });
    });

    // Chat controls
    sendMessage.addEventListener('click', sendChatMessage);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendChatMessage();
        }
    });

    document.getElementById('close-chat').addEventListener('click', () => {
        chatWindow.classList.add('hidden');
    });

    document.getElementById('minimize-chat').addEventListener('click', () => {
        chatWindow.classList.add('hidden');
    });

    // Drag functionality
    let startX, startY, initialX, initialY;

    characterContainer.addEventListener('mousedown', (e) => {
        if (e.button === 0) { // Left click only
            isDragging = true;
            startX = e.clientX;
            startY = e.clientY;
            const rect = characterContainer.getBoundingClientRect();
            initialX = rect.left;
            initialY = rect.top;
        }
    });

    document.addEventListener('mousemove', (e) => {
        if (isDragging) {
            const deltaX = e.clientX - startX;
            const deltaY = e.clientY - startY;
            characterContainer.style.left = (initialX + deltaX) + 'px';
            characterContainer.style.top = (initialY + deltaY) + 'px';
            characterContainer.style.transform = 'none';
        }
    });

    document.addEventListener('mouseup', () => {
        setTimeout(() => {
            isDragging = false;
        }, 100);
    });

    // IPC listeners
    ipcRenderer.on('quick-action', (event, action) => {
        handleQuickAction(action);
    });

    ipcRenderer.on('activate-voice', () => {
        activateVoice();
    });

    ipcRenderer.on('open-settings', () => {
        // TODO: Implement settings window
        showBubble('Settings coming soon!');
    });
}

// Character States
function setCharacterState(state) {
    character.className = state;
    currentState = state;
    
    switch(state) {
        case 'idle':
            statusBadge.textContent = 'Ready';
            statusBadge.style.color = '#4ade80';
            break;
        case 'talking':
            statusBadge.textContent = 'Speaking';
            statusBadge.style.color = '#fbbf24';
            break;
        case 'listening':
            statusBadge.textContent = 'Listening';
            statusBadge.style.color = '#60a5fa';
            voiceVisualizer.classList.remove('hidden');
            break;
        case 'working':
            statusBadge.textContent = 'Working';
            statusBadge.style.color = '#f87171';
            break;
    }
}

// Chat Bubble
function showBubble(text, duration = 3000) {
    bubbleText.textContent = text;
    chatBubble.classList.remove('hidden');
    setCharacterState('talking');
    
    setTimeout(() => {
        chatBubble.classList.add('hidden');
        if (currentState === 'talking') {
            setCharacterState('idle');
        }
    }, duration);
}

// Quick Menu
function showQuickMenu() {
    quickMenu.classList.remove('hidden');
}

function hideQuickMenu() {
    quickMenu.classList.add('hidden');
}

// Chat Window
function toggleChat() {
    chatWindow.classList.toggle('hidden');
    if (!chatWindow.classList.contains('hidden')) {
        chatInput.focus();
    }
}

async function sendChatMessage() {
    const message = chatInput.value.trim();
    if (!message) return;

    // Add user message
    addMessage(message, 'user');
    chatInput.value = '';

    // Set working state
    setCharacterState('working');
    showBubble('Thinking...');

    // Send to AI
    const response = await ipcRenderer.invoke('ai-chat', message);
    
    if (response.success) {
        addMessage(response.data.response, 'ai');
        showBubble(response.data.response, 5000);
    } else {
        addMessage('Sorry, I encountered an error: ' + response.error, 'ai');
        showBubble('Oops! Something went wrong.', 3000);
    }
    
    setCharacterState('idle');
}

function addMessage(text, type) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    messageDiv.textContent = text;
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Quick Actions
async function handleQuickAction(action) {
    setCharacterState('working');
    
    switch(action) {
        // App Launches
        case 'open-chrome':
            showBubble('Opening Chrome...');
            const chromeResult = await ipcRenderer.invoke('app-launch', 'chrome');
            showBubble(chromeResult.success ? 'Chrome opened!' : 'Failed to open Chrome');
            break;
            
        case 'open-notepad':
            showBubble('Opening Notepad...');
            const notepadResult = await ipcRenderer.invoke('app-launch', 'notepad');
            showBubble(notepadResult.success ? 'Notepad opened!' : 'Failed to open Notepad');
            break;
            
        case 'open-calculator':
            showBubble('Opening Calculator...');
            const calcResult = await ipcRenderer.invoke('app-launch', 'calculator');
            showBubble(calcResult.success ? 'Calculator opened!' : 'Failed to open Calculator');
            break;
            
        case 'open-vscode':
            showBubble('Opening VS Code...');
            const vscodeResult = await ipcRenderer.invoke('app-launch', 'vscode');
            showBubble(vscodeResult.success ? 'VS Code opened!' : 'Failed to open VS Code');
            break;
            
        // Volume Controls
        case 'volume-up':
            showBubble('Volume up!');
            await ipcRenderer.invoke('volume-control', 'increase', 10);
            break;
            
        case 'volume-down':
            showBubble('Volume down!');
            await ipcRenderer.invoke('volume-control', 'decrease', 10);
            break;
            
        // Screenshot
        case 'screenshot':
            showBubble('Taking screenshot...');
            const screenshotResult = await ipcRenderer.invoke('screenshot');
            showBubble(screenshotResult.success ? 'Screenshot saved!' : 'Failed to take screenshot');
            break;
            
        // Lock PC
        case 'lock':
            const confirmLock = window.confirm('Lock your PC?');
            if (confirmLock) {
                showBubble('Locking PC...');
                await ipcRenderer.invoke('system-control', 'lock');
            }
            break;
        
        case 'voice':
            activateVoice();
            break;
            
        case 'play-music':
        case 'music':
            showBubble('What music would you like to play?');
            const musicQuery = prompt('Enter song/artist name:');
            if (musicQuery) {
                const result = await ipcRenderer.invoke('music-control', 'play', musicQuery);
                if (result.success) {
                    showBubble(`Playing ${musicQuery}...`);
                } else {
                    showBubble('Could not play music: ' + result.error);
                }
            }
            break;
            
        case 'whatsapp':
            showBubble('Opening WhatsApp...');
            const contact = prompt('Enter contact name:');
            const message = prompt('Enter message:');
            if (contact && message) {
                const result = await ipcRenderer.invoke('whatsapp-send', contact, message);
                if (result.success) {
                    showBubble(`Message sent to ${contact}!`);
                } else {
                    showBubble('Failed to send: ' + result.error);
                }
            }
            break;
            
        case 'files':
        case 'file-search':
            showBubble('Searching files...');
            const searchQuery = prompt('Search for:');
            if (searchQuery) {
                const result = await ipcRenderer.invoke('file-operation', 'search', { query: searchQuery });
                if (result.success) {
                    showBubble(`Found ${result.data.files?.length || 0} files!`);
                    // TODO: Show results in a window
                } else {
                    showBubble('Search failed: ' + result.error);
                }
            }
            break;
            
        case 'code':
        case 'code-execute':
            showBubble('Ready to execute code...');
            const code = prompt('Enter Python code:');
            if (code) {
                const result = await ipcRenderer.invoke('execute-code', code, 'python');
                if (result.success) {
                    showBubble('Code executed!');
                    addMessage('Code: ' + code, 'user');
                    addMessage('Output: ' + result.data.output, 'ai');
                    toggleChat();
                } else {
                    showBubble('Execution failed: ' + result.error);
                }
            }
            break;
            
        case 'chat':
            toggleChat();
            break;
    }
    
    if (currentState === 'working') {
        setCharacterState('idle');
    }
}
            const message = prompt('Enter message:');
            if (contact && message) {
                const result = await ipcRenderer.invoke('whatsapp-send', contact, message);
                if (result.success) {
                    showBubble(`Message sent to ${contact}!`);
                } else {
                    showBubble('Failed to send: ' + result.error);
                }
            }
            break;
            
        case 'files':
        case 'file-search':
            showBubble('Searching files...');
            const searchQuery = prompt('Search for:');
            if (searchQuery) {
                const result = await ipcRenderer.invoke('file-operation', 'search', { query: searchQuery });
                if (result.success) {
                    showBubble(`Found ${result.data.files?.length || 0} files!`);
                    // TODO: Show results in a window
                } else {
                    showBubble('Search failed: ' + result.error);
                }
            }
            break;
            
        case 'code':
        case 'code-execute':
            showBubble('Ready to execute code...');
            const code = prompt('Enter Python code:');
            if (code) {
                const result = await ipcRenderer.invoke('execute-code', code, 'python');
                if (result.success) {
                    showBubble('Code executed!');
                    addMessage('Code: ' + code, 'user');
                    addMessage('Output: ' + result.data.output, 'ai');
                    toggleChat();
                } else {
                    showBubble('Execution failed: ' + result.error);
                }
            }
            break;
            
        case 'system':
            showBubble('System controls...');
            const systemAction = prompt('Action (shutdown/restart/sleep/lock):');
            if (systemAction) {
                const confirm = window.confirm(`Are you sure you want to ${systemAction}?`);
                if (confirm) {
                    const result = await ipcRenderer.invoke('system-control', systemAction);
                    if (result.success) {
                        showBubble(`Executing ${systemAction}...`);
                    } else {
                        showBubble('Failed: ' + result.error);
                    }
                }
            }
            break;
            
        case 'chat':
            toggleChat();
            break;
            
        case 'settings':
            showBubble('Settings coming soon!');
            break;
    }
    
    if (currentState === 'working') {
        setCharacterState('idle');
    }
}

// Voice Control
function activateVoice() {
    setCharacterState('listening');
    showBubble('Listening...');
    
    // TODO: Implement actual voice recognition
    // For now, simulate with prompt
    setTimeout(() => {
        const command = prompt('Enter voice command:');
        if (command) {
            handleVoiceCommand(command);
        } else {
            voiceVisualizer.classList.add('hidden');
            setCharacterState('idle');
        }
    }, 500);
}

async function handleVoiceCommand(command) {
    voiceVisualizer.classList.add('hidden');
    setCharacterState('working');
    showBubble('Processing...');
    
    const result = await ipcRenderer.invoke('voice-command', command);
    
    if (result.success) {
        showBubble(result.data.response || 'Command executed!');
    } else {
        showBubble('Sorry, I did not understand that.');
    }
    
    setCharacterState('idle');
}

// System Stats
async function startStatsUpdate() {
    updateStats();
    setInterval(updateStats, 2000);
}

async function updateStats() {
    const result = await ipcRenderer.invoke('get-stats');
    
    if (result.success) {
        cpuStat.textContent = result.data.cpu || '--';
        ramStat.textContent = result.data.ram || '--';
        statsDisplay.classList.remove('hidden');
    }
}

// Welcome
function showWelcomeMessage() {
    setTimeout(() => {
        showBubble('Hi! I\'m ANANYA, your AI assistant! 👋', 4000);
    }, 1000);
}

// Utility
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}
