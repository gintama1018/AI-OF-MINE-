# Create main.js
@"
/**
 * ANANYA AI - Premium User Interface
 * Functionality for the modern AI assistant UI
 */

// ==================== Core Variables ====================
let isListening = false;
let currentSection = 'assistant';
let lastStats = Date.now();

// ==================== DOM Elements ====================
const navItems = document.querySelectorAll('.nav-item');
const sections = document.querySelectorAll('.section');
const voiceOrb = document.getElementById('voiceOrb');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const chatContainer = document.getElementById('chatContainer');
const toast = document.getElementById('toast');
const sectionTitle = document.getElementById('sectionTitle');

// Elements for music section
const songInput = document.getElementById('songInput');
const platformSelect = document.getElementById('platformSelect');
const playSongBtn = document.getElementById('playSongBtn');
const pauseSongBtn = document.getElementById('pauseSongBtn');

// Elements for files section
const fileSearchInput = document.getElementById('fileSearchInput');
const searchFilesBtn = document.getElementById('searchFilesBtn');
const fileResults = document.getElementById('fileResults');

// Elements for code section
const codeInput = document.getElementById('codeInput');
const executeCodeBtn = document.getElementById('executeCodeBtn');
const codeOutput = document.getElementById('codeOutput');

// Elements for system section
const systemBtns = document.querySelectorAll('.system-btn');

// ==================== Navigation & Section Switching ====================
navItems.forEach(item => {
    item.addEventListener('click', (e) => {
        e.preventDefault();
        
        // Get section ID
        const sectionId = item.getAttribute('data-section');
        
        // Update active nav item
        navItems.forEach(nav => nav.classList.remove('active'));
        item.classList.add('active');
        
        // Update section display
        sections.forEach(section => section.classList.remove('active'));
        document.getElementById(`${sectionId}-section`).classList.add('active');
        
        // Update current section
        currentSection = sectionId;
        
        // Update section title
        sectionTitle.textContent = sectionId.charAt(0).toUpperCase() + sectionId.slice(1);
    });
});

// ==================== Voice Control ====================
voiceOrb.addEventListener('click', toggleVoiceAssistant);

function toggleVoiceAssistant() {
    isListening = !isListening;
    voiceOrb.classList.toggle('listening', isListening);
    
    if (isListening) {
        showToast('🎤', 'Listening for commands...');
        startVoiceRecognition();
    } else {
        showToast('🔇', 'Voice recognition stopped');
    }
}

async function startVoiceRecognition() {
    try {
        const response = await fetch('/api/voice/listen', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        // This is a mock - in a real app, we'd use WebSockets or SSE
        // to get continuous updates from the backend
        setTimeout(() => {
            if (isListening) {
                isListening = false;
                voiceOrb.classList.remove('listening');
                showToast('✅', 'Command recognized');
            }
        }, 3000);
        
    } catch (error) {
        console.error('Voice recognition error:', error);
        showToast('❌', 'Voice recognition failed');
        isListening = false;
        voiceOrb.classList.remove('listening');
    }
}

// ==================== Chat Assistant ====================
sendBtn.addEventListener('click', sendMessage);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

async function sendMessage() {
    const query = userInput.value.trim();
    if (!query) return;
    
    // Add user message to chat
    addMessage('user', query);
    
    // Clear input
    userInput.value = '';
    
    // Show thinking message
    const thinkingId = addMessage('system', '🤔 Thinking...');
    
    try {
        const response = await fetch('/api/ai/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query })
        });
        
        const data = await response.json();
        
        // Replace thinking message with actual response
        replaceMessage(thinkingId, 'system', data.response);
        
    } catch (error) {
        console.error('AI chat error:', error);
        replaceMessage(thinkingId, 'system', 'Sorry, there was an error processing your request.');
    }
}

function addMessage(type, text) {
    const messageId = 'msg_' + Date.now();
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    messageDiv.id = messageId;
    
    messageDiv.innerHTML = \`
        <div class="message-content">
            <p>${text}</p>
        </div>
    \`;
    
    chatContainer.appendChild(messageDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    
    return messageId;
}

function replaceMessage(messageId, type, text) {
    const messageDiv = document.getElementById(messageId);
    if (!messageDiv) return;
    
    messageDiv.className = `message ${type}`;
    messageDiv.innerHTML = \`
        <div class="message-content">
            <p>${text}</p>
        </div>
    \`;
    
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

// ==================== Music Player ====================
playSongBtn.addEventListener('click', playSong);
pauseSongBtn.addEventListener('click', pauseSong);

async function playSong() {
    const song = songInput.value.trim();
    const platform = platformSelect.value;
    
    if (!song) {
        showToast('❌', 'Please enter a song name');
        return;
    }
    
    showToast('⏳', 'Finding and playing song...');
    
    try {
        const response = await fetch('/api/music/play', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                song,
                platform
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showToast('🎵', `Playing "${song}" on ${platform}`);
        } else {
            showToast('❌', data.error || 'Failed to play music');
        }
        
    } catch (error) {
        console.error('Music play error:', error);
        showToast('❌', 'Could not play song');
    }
}

async function pauseSong() {
    try {
        const response = await fetch('/api/music/pause', {
            method: 'POST'
        });
        
        showToast('⏸️', 'Music paused');
        
    } catch (error) {
        console.error('Music pause error:', error);
        showToast('❌', 'Could not pause music');
    }
}

// ==================== File Management ====================
searchFilesBtn.addEventListener('click', searchFiles);

async function searchFiles() {
    const query = fileSearchInput.value.trim();
    
    if (!query) {
        showToast('❌', 'Please enter a search term');
        return;
    }
    
    fileResults.innerHTML = '<p style="text-align: center; color: #8c96a6;">Searching files...</p>';
    
    try {
        const response = await fetch('/api/files/search', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query })
        });
        
        const data = await response.json();
        
        if (data.files && data.files.length > 0) {
            fileResults.innerHTML = data.files.map(file => \`
                <div class="result-item" onclick="openFile('${file}')">
                    <div class="file-name">📄 ${file}</div>
                </div>
            \`).join('');
            
            showToast('✅', `Found ${data.files.length} files`);
        } else {
            fileResults.innerHTML = '<p style="text-align: center; color: #8c96a6;">No files found matching your query</p>';
            showToast('ℹ️', 'No files found');
        }
        
    } catch (error) {
        console.error('File search error:', error);
        fileResults.innerHTML = '<p style="text-align: center; color: var(--error);">Error searching files</p>';
        showToast('❌', 'File search failed');
    }
}

async function openFile(filepath) {
    try {
        const response = await fetch('/api/files/open', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ filepath })
        });
        
        showToast('📂', `Opening ${filepath.split('/').pop()}`);
        
    } catch (error) {
        console.error('File open error:', error);
        showToast('❌', 'Could not open file');
    }
}

// ==================== Code Execution ====================
executeCodeBtn.addEventListener('click', executeCode);

async function executeCode() {
    const code = codeInput.value.trim();
    
    if (!code) {
        showToast('❌', 'Please enter some code');
        return;
    }
    
    codeOutput.innerHTML = 'Running code...';
    codeOutput.style.display = 'block';
    
    try {
        const response = await fetch('/api/code/execute', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                code,
                language: 'python'
            })
        });
        
        const data = await response.json();
        
        if (data.error) {
            codeOutput.innerHTML = \`<span style="color: var(--error);">\${data.error}</span>\`;
        } else {
            codeOutput.innerHTML = data.output || 'Code executed successfully with no output';
        }
        
    } catch (error) {
        console.error('Code execution error:', error);
        codeOutput.innerHTML = \`<span style="color: var(--error);">Error: \${error.message}</span>\`;
    }
}

// ==================== System Controls ====================
systemBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const action = btn.getAttribute('data-action');
        systemAction(action);
    });
});

async function systemAction(action) {
    // Confirmation before proceeding
    const confirmMsg = {
        'shutdown': 'Are you sure you want to shut down your computer?',
        'restart': 'Are you sure you want to restart your computer?',
        'sleep': 'Are you sure you want to put your computer to sleep?',
        'lock': 'Are you sure you want to lock your computer?'
    };
    
    if (!confirm(confirmMsg[action] || 'Are you sure?')) {
        return;
    }
    
    showToast('⏳', `Initiating ${action}...`);
    
    try {
        const response = await fetch('/api/system/control', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ action })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showToast('✅', data.message);
        } else {
            showToast('❌', data.error || 'Action failed');
        }
        
    } catch (error) {
        console.error('System control error:', error);
        showToast('❌', 'System action failed');
    }
}

// ==================== Utils & Helpers ====================

// Show toast notification
function showToast(icon, message) {
    const toastIcon = document.getElementById('toastIcon');
    const toastMessage = document.getElementById('toastMessage');
    
    toastIcon.textContent = icon;
    toastMessage.textContent = message;
    
    toast.classList.add('show');
    
    // Auto-hide after animation
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Update system stats
async function updateStats() {
    // Limit updates to every 5 seconds
    const now = Date.now();
    if (now - lastStats < 5000) return;
    lastStats = now;
    
    try {
        const response = await fetch('/api/stats');
        const data = await response.json();
        
        document.getElementById('cpuStat').textContent = data.cpu;
        document.getElementById('ramStat').textContent = data.ram;
        
    } catch (error) {
        console.error('Stats update error:', error);
    }
}

// Update current time
function updateTime() {
    const now = new Date();
    const hours = now.getHours().toString().padStart(2, '0');
    const minutes = now.getMinutes().toString().padStart(2, '0');
    
    document.getElementById('timeStat').textContent = `${hours}:${minutes}`;
}

// ==================== Initialization ====================
function init() {
    // Initial stats update
    updateStats();
    updateTime();
    
    // Set intervals
    setInterval(updateStats, 5000);
    setInterval(updateTime, 1000);
    
    // Welcome message
    setTimeout(() => {
        showToast('👋', 'Welcome to ANANYA AI!');
    }, 1000);
    
    console.log('ANANYA AI - UI Initialized');
}

// Start the app
document.addEventListener('DOMContentLoaded', init);

// Global function for file opening (used in search results)
window.openFile = openFile;
"@ | Out-File -FilePath "c:\Users\hp\ONE LAST TIME\jarvis\new_ui\static\js\main.js" -Encoding UTF8

Write-Host "✅ Interactive JavaScript functionality created" -ForegroundColor Green