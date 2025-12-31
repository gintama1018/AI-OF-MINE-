// ==========================================
// ANANYA UI - Command Handler
// ==========================================

class CommandHandler {
    constructor() {
        this.micButton = document.getElementById('micButton');
        this.commandInput = document.getElementById('commandInput');
        this.isListening = false;
        this.currentMode = null;
        this.currentLanguage = null;
        this.currentStyle = null;
        this.init();
    }

    init() {
        // Mic button handler
        this.micButton.addEventListener('click', () => {
            this.toggleVoiceInput();
        });

        // Command input handler
        this.commandInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const command = e.target.value.trim();
                if (command) {
                    this.processCommand(command);
                    e.target.value = '';
                    this.hideSuggestions();
                }
            }
        });

        // Show suggestions on input
        this.commandInput.addEventListener('input', (e) => {
            this.showSuggestions(e.target.value);
        });

        // Hide suggestions on blur
        this.commandInput.addEventListener('blur', () => {
            setTimeout(() => this.hideSuggestions(), 200);
        });

        // Initialize command suggestions
        this.initSuggestions();
    }

    initSuggestions() {
        this.suggestions = [
            // New Features
            'show analytics',
            'stats',
            'switch universe ocean',
            'switch universe fire',
            'switch universe forest',
            'switch universe sakura',
            'notes',
            'calculator',
            'timer 5',
            'timer 10',
            'stopwatch',
            'dnd 30',
            'do not disturb',
            'color picker',
            
            // YouTube
            'youtube lofi music',
            'youtube gaming highlights',
            'youtube tutorials',
            
            // WhatsApp
            'whatsapp send to Mom Hello!',
            'whatsapp',
            
            // Gmail
            'gmail send to john@example.com subject Meeting body Lets meet at 5pm',
            'gmail read',
            'gmail',
            
            // Browser Apps
            'open chrome',
            'instagram',
            'chatgpt',
            'github',
            'spotify',
            
            // System Apps
            'open notepad',
            'open calculator',
            'task manager',
            'open vscode',
            
            // Volume
            'volume up',
            'volume down',
            'mute',
            'volume 50',
            
            // Screenshot
            'screenshot',
            'screen capture',
            
            // Files
            'organize downloads',
            'clean system',
            'find duplicates',
            'backup files',
            
            // System Power
            'shutdown in 30 minutes',
            'restart',
            'lock',
            
            // AI
            'translate to spanish Hello',
            'summarize This is a long text',
            'define artificial intelligence',
            'what is quantum computing',
            
            // Music
            'play music',
            'play lofi',
            
            // Modals
            'send message',
            'generate code',
            'create image',
            'system settings',
            'show analytics'
        ];

        // Create suggestion dropdown
        this.suggestionBox = document.createElement('div');
        this.suggestionBox.style.cssText = `
            position: absolute;
            bottom: 100%;
            left: 0;
            right: 0;
            max-height: 200px;
            overflow-y: auto;
            background: rgba(0, 0, 0, 0.95);
            border: 2px solid #0ff;
            border-bottom: none;
            display: none;
            z-index: 1000;
        `;
        this.commandInput.parentElement.style.position = 'relative';
        this.commandInput.parentElement.appendChild(this.suggestionBox);
    }

    showSuggestions(input) {
        if (!input || input.length < 2) {
            this.hideSuggestions();
            return;
        }

        const filtered = this.suggestions.filter(s => 
            s.toLowerCase().includes(input.toLowerCase())
        ).slice(0, 8);

        if (filtered.length === 0) {
            this.hideSuggestions();
            return;
        }

        this.suggestionBox.innerHTML = filtered.map(suggestion => `
            <div class="suggestion-item" onclick="commandHandler.selectSuggestion('${suggestion.replace(/'/g, "\\'")}')" style="
                padding: 10px 15px;
                cursor: pointer;
                border-bottom: 1px solid rgba(0, 255, 255, 0.2);
                color: #0ff;
                transition: background 0.2s;
            " onmouseover="this.style.background='rgba(0, 255, 255, 0.1)'" 
               onmouseout="this.style.background='transparent'">
                ${suggestion}
            </div>
        `).join('');

        this.suggestionBox.style.display = 'block';
    }

    hideSuggestions() {
        if (this.suggestionBox) {
            this.suggestionBox.style.display = 'none';
        }
    }

    selectSuggestion(suggestion) {
        this.commandInput.value = suggestion;
        this.hideSuggestions();
        this.commandInput.focus();
    }

    toggleVoiceInput() {
        this.isListening = !this.isListening;
        
        if (this.isListening) {
            this.micButton.classList.add('active');
            this.startVoiceRecognition();
        } else {
            this.micButton.classList.remove('active');
            this.stopVoiceRecognition();
        }
    }

    async startVoiceRecognition() {
        try {
            // Check if browser supports Web Speech API
            if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
                this.showNotification('Voice recognition not supported', 'error');
                this.micButton.classList.remove('active');
                this.isListening = false;
                return;
            }

            // Initialize speech recognition
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            this.recognition = new SpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.interimResults = false;
            this.recognition.lang = 'en-US';

            this.recognition.onstart = () => {
                console.log('🎤 Voice recognition started');
                this.showNotification('Listening...', 'success');
            };

            this.recognition.onend = () => {
                console.log('🎤 Voice recognition ended');
                this.micButton.classList.remove('active');
                this.isListening = false;
            };

            this.recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                console.log('🎤 Heard:', transcript);
                
                this.commandInput.value = transcript;
                this.processCommand(transcript);
                this.commandInput.value = '';
            };

            this.recognition.onerror = (event) => {
                console.error('🎤 Recognition error:', event.error);
                this.showNotification(`Voice error: ${event.error}`, 'error');
                this.micButton.classList.remove('active');
                this.isListening = false;
            };

            // Start recognition
            this.recognition.start();
            
        } catch (error) {
            console.error('Voice recognition error:', error);
            this.showNotification('Voice recognition failed', 'error');
            this.micButton.classList.remove('active');
            this.isListening = false;
        }
    }

    stopVoiceRecognition() {
        if (this.recognition) {
            this.recognition.stop();
            this.recognition = null;
        }
        console.log('🎤 Voice recognition stopped');
    }

    async processCommand(command) {
        const cmd = command.toLowerCase();
        
        console.log('Processing command:', command);

        // Track command in analytics if available
        const startTime = Date.now();
        let success = false;
        
        try {
            // ==================== NEW FEATURES ====================
            
            // Universe Switching
            if (cmd.includes('switch universe') || cmd.includes('change universe')) {
                const universes = ['space', 'ocean', 'fire', 'forest', 'sakura'];
                const match = universes.find(u => cmd.includes(u));
                if (match && window.universeManager) {
                    window.universeManager.switchUniverse(match);
                    this.showNotification(`Switched to ${match.charAt(0).toUpperCase() + match.slice(1)} Universe`);
                    success = true;
                } else {
                    this.showNotification('Available universes: Space, Ocean, Fire, Forest, Sakura');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // Analytics Dashboard
            if (cmd.includes('show analytics') || cmd.includes('analytics') || cmd === 'stats') {
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.showDashboard();
                    success = true;
                } else {
                    this.showNotification('Analytics not available');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // Quick Notes
            if (cmd.includes('notes') || cmd === 'note') {
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.openQuickNotes();
                    success = true;
                } else {
                    this.showNotification('Quick Notes not available');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // Calculator
            if (cmd === 'calculator' || cmd === 'calc') {
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.openCalculator();
                    success = true;
                } else {
                    this.showNotification('Calculator not available');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // Timer
            if (cmd.includes('timer')) {
                const match = command.match(/timer (\d+)/i);
                if (match && window.quickWinFeatures) {
                    const minutes = parseInt(match[1]);
                    window.quickWinFeatures.startTimer(minutes);
                    this.showNotification(`Timer set for ${minutes} minutes`);
                    success = true;
                } else {
                    this.showNotification('Usage: timer [minutes]');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // Stopwatch
            if (cmd === 'stopwatch' || cmd === 'start stopwatch') {
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.startStopwatch();
                    success = true;
                } else {
                    this.showNotification('Stopwatch not available');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // DND Mode
            if (cmd.includes('dnd') || cmd.includes('do not disturb')) {
                const match = command.match(/(\d+)/);
                const minutes = match ? parseInt(match[1]) : 60;
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.enableDND(minutes);
                    success = true;
                } else {
                    this.showNotification('DND mode not available');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // Color Picker
            if (cmd === 'color picker' || cmd === 'pick color') {
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.pickColor();
                    success = true;
                } else {
                    this.showNotification('Color Picker not available');
                }
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.trackCommand(command, success);
                }
                return;
            }
            
            // ==================== YOUTUBE ====================
            if (cmd.includes('youtube') && !cmd.includes('open')) {
                const query = command.replace(/youtube/gi, '').trim();
                await API.call('/api/browser/youtube', 'POST', { query });
                this.showNotification(`Opening YouTube: ${query}`);
                success = true;
            }
            
            // ==================== WHATSAPP ====================
            else if (cmd.includes('whatsapp send')) {
                const match = command.match(/whatsapp send to (.+?) (.+)/i);
                if (match) {
                    await API.sendMessage('whatsapp', match[1], match[2]);
                    this.showNotification(`Message sent to ${match[1]}`);
                    success = true;
                } else {
                    modalHandler.open('message');
                }
            }
            
            // ==================== GMAIL ====================
            else if (cmd.includes('gmail send')) {
                const match = command.match(/gmail send to (.+?) subject (.+?) body (.+)/i);
                if (match) {
                    await API.sendMessage('email', match[1], match[3]);
                    this.showNotification(`Email sent to ${match[1]}`);
                    success = true;
                } else {
                    modalHandler.open('message');
                }
            }
            else if (cmd.includes('gmail read') || cmd.includes('read email')) {
                const result = await API.call('/api/email/read', 'GET');
                this.showNotification('Opening emails...');
                modalHandler.open('message');
                success = true;
            }
            
            // ==================== BROWSER APPS ====================
            else if (cmd.includes('open chrome') || cmd === 'chrome') {
                await API.launchApp('chrome');
                this.showNotification('Opening Chrome');
            }
            else if (cmd === 'gmail') {
                await API.call('/api/browser/open', 'POST', { url: 'https://gmail.com' });
                this.showNotification('Opening Gmail');
            }
            else if (cmd === 'whatsapp') {
                await API.call('/api/browser/open', 'POST', { url: 'https://web.whatsapp.com' });
                this.showNotification('Opening WhatsApp Web');
            }
            else if (cmd === 'instagram') {
                await API.call('/api/browser/open', 'POST', { url: 'https://instagram.com' });
                this.showNotification('Opening Instagram');
            }
            else if (cmd === 'chatgpt') {
                await API.call('/api/browser/open', 'POST', { url: 'https://chat.openai.com' });
                this.showNotification('Opening ChatGPT');
            }
            else if (cmd === 'github') {
                await API.call('/api/browser/open', 'POST', { url: 'https://github.com' });
                this.showNotification('Opening GitHub');
            }
            else if (cmd === 'spotify') {
                await API.call('/api/browser/open', 'POST', { url: 'https://open.spotify.com' });
                this.showNotification('Opening Spotify');
            }
            
            // ==================== SYSTEM APPS ====================
            else if (cmd.includes('open notepad') || cmd === 'notepad') {
                await API.launchApp('notepad');
                this.showNotification('Opening Notepad');
            }
            else if (cmd.includes('open calculator') || cmd === 'calculator') {
                await API.launchApp('calculator');
                this.showNotification('Opening Calculator');
            }
            else if (cmd.includes('task manager')) {
                await API.launchApp('taskmgr');
                this.showNotification('Opening Task Manager');
            }
            else if (cmd.includes('open vscode') || cmd === 'vscode') {
                await API.launchApp('code');
                this.showNotification('Opening VS Code');
            }
            
            // ==================== VOLUME CONTROL ====================
            else if (cmd.includes('volume up') || cmd.includes('increase volume')) {
                await API.call('/api/system/volume', 'POST', { action: 'increase' });
                this.showNotification('Volume increased');
            }
            else if (cmd.includes('volume down') || cmd.includes('decrease volume')) {
                await API.call('/api/system/volume', 'POST', { action: 'decrease' });
                this.showNotification('Volume decreased');
            }
            else if (cmd.includes('mute') || cmd.includes('unmute')) {
                await API.call('/api/system/volume', 'POST', { action: 'mute' });
                this.showNotification('Volume muted');
            }
            else if (cmd.includes('volume') && cmd.match(/\d+/)) {
                const level = parseInt(cmd.match(/\d+/)[0]);
                await API.call('/api/system/volume', 'POST', { action: 'set', level });
                this.showNotification(`Volume set to ${level}%`);
            }
            
            // ==================== SCREENSHOT ====================
            else if (cmd.includes('screenshot') || cmd.includes('screen capture')) {
                await API.takeScreenshot();
                this.showNotification('Screenshot taken');
            }
            
            // ==================== FILE OPERATIONS ====================
            else if (cmd.includes('organize downloads')) {
                await API.fileOperation('organize');
                this.showNotification('Organizing downloads...');
            }
            else if (cmd.includes('clean') || cmd.includes('cleanup')) {
                await API.fileOperation('clean');
                this.showNotification('Cleaning temp files...');
            }
            else if (cmd.includes('find duplicate')) {
                await API.fileOperation('duplicates');
                this.showNotification('Scanning for duplicates...');
            }
            else if (cmd.includes('backup')) {
                await API.fileOperation('backup');
                this.showNotification('Starting backup...');
            }
            
            // ==================== SYSTEM POWER ====================
            else if (cmd.includes('shutdown')) {
                const match = cmd.match(/(\d+) (minute|hour)/);
                if (match) {
                    this.showNotification(`Shutdown scheduled in ${match[1]} ${match[2]}s`);
                    await API.call('/api/system/power', 'POST', { 
                        action: 'shutdown', 
                        delay: parseInt(match[1]) 
                    });
                } else {
                    this.showNotification('System shutdown initiated');
                }
            }
            else if (cmd.includes('restart')) {
                this.showNotification('System restart initiated');
                await API.call('/api/system/power', 'POST', { action: 'restart' });
            }
            else if (cmd.includes('lock')) {
                await API.call('/api/system/power', 'POST', { action: 'lock' });
                this.showNotification('System locked');
            }
            
            // ==================== AI TRANSLATION ====================
            else if (cmd.includes('translate to')) {
                const match = command.match(/translate to (\w+) (.+)/i);
                if (match) {
                    const result = await API.chat(`Translate to ${match[1]}: ${match[2]}`);
                    this.showNotification('Translation completed');
                    this.showAIResponse(result.response);
                }
            }
            
            // ==================== AI SUMMARIZE ====================
            else if (cmd.includes('summarize')) {
                const text = command.replace(/summarize/gi, '').trim();
                const result = await API.chat(`Summarize: ${text}`);
                this.showAIResponse(result.response);
            }
            
            // ==================== AI DEFINE ====================
            else if (cmd.includes('define') || cmd.includes('what is')) {
                const result = await API.chat(command);
                this.showAIResponse(result.response);
            }
            
            // ==================== MUSIC ====================
            else if (cmd.includes('music') || cmd.includes('play') || cmd.includes('song')) {
                modalHandler.open('music');
            }
            
            // ==================== MESSAGING ====================
            else if (cmd.includes('message') || cmd.includes('email')) {
                modalHandler.open('message');
            }
            
            // ==================== FILES ====================
            else if (cmd.includes('file') || cmd.includes('folder')) {
                modalHandler.open('files');
            }
            
            // ==================== CODE ====================
            else if (cmd.includes('code') || cmd.includes('program') || cmd.includes('script')) {
                modalHandler.open('code');
            }
            
            // ==================== IMAGE ====================
            else if (cmd.includes('image') || cmd.includes('generate') || cmd.includes('picture')) {
                modalHandler.open('image');
            }
            
            // ==================== SYSTEM ====================
            else if (cmd.includes('system') || cmd.includes('settings')) {
                modalHandler.open('system');
            }
            
            // ==================== AUTOMATION ====================
            else if (cmd.includes('automat') || cmd.includes('routine') || cmd.includes('workflow')) {
                modalHandler.open('automation');
            }
            
            // ==================== ANALYTICS ====================
            else if (cmd.includes('stats') || cmd.includes('analytics') || cmd.includes('usage')) {
                modalHandler.open('analytics');
            }
            
            // ==================== DEFAULT: AI CHAT ====================
            else {
                const response = await API.chat(command);
                this.showAIResponse(response.response || response.message);
            }
            
        } catch (error) {
            console.error('Command error:', error);
            this.showNotification('Failed to execute command', 'error');
        }
    }
    
    showAIResponse(response) {
        // Create AI response modal
        const modal = document.createElement('div');
        modal.style.cssText = `
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: rgba(0, 0, 0, 0.95);
            border: 2px solid #0ff;
            padding: 30px;
            max-width: 600px;
            max-height: 70vh;
            overflow-y: auto;
            z-index: 9999;
            box-shadow: 0 0 50px rgba(0, 255, 255, 0.6);
            animation: slideIn 0.3s ease;
        `;
        
        modal.innerHTML = `
            <div style="color: #0ff; font-size: 20px; margin-bottom: 20px; letter-spacing: 3px;">AI RESPONSE</div>
            <div style="color: #0ff; line-height: 1.8; white-space: pre-wrap;">${response}</div>
            <button onclick="this.parentElement.remove()" style="
                margin-top: 20px;
                padding: 10px 20px;
                background: rgba(0, 255, 255, 0.1);
                border: 2px solid #0ff;
                color: #0ff;
                cursor: pointer;
                width: 100%;
            ">CLOSE</button>
        `;
        
        document.body.appendChild(modal);
        setTimeout(() => modal.remove(), 15000); // Auto-close after 15s
    }

    // Music Control
    async playMusic(type) {
        try {
            const search = document.getElementById('musicSearch')?.value || type || 'lofi';
            const result = await API.playMusic(search);
            this.showNotification(`Playing: ${search}`);
            modalHandler.close();
        } catch (error) {
            this.showNotification('Failed to play music', 'error');
        }
    }

    // Messaging
    async sendMessage(platform) {
        try {
            const recipient = document.getElementById('msgRecipient')?.value;
            const content = document.getElementById('msgContent')?.value;
            
            if (!recipient || !content) {
                this.showNotification('Please fill in all fields', 'error');
                return;
            }

            const result = await API.sendMessage(platform || 'whatsapp', recipient, content);
            this.showNotification(`Message sent via ${platform || 'default'}`);
            modalHandler.close();
        } catch (error) {
            this.showNotification('Failed to send message', 'error');
        }
    }

    // File Operations
    async fileOperation(operation) {
        try {
            const result = await API.fileOperation(operation);
            this.showNotification(`File operation: ${operation} started`);
            modalHandler.close();
        } catch (error) {
            this.showNotification('File operation failed', 'error');
        }
    }

    // Code Assistant
    setCodeMode(mode) {
        this.currentMode = mode;
        this.showNotification(`Mode set to: ${mode}`);
    }

    setCodeLanguage(language) {
        this.currentLanguage = language;
        this.showNotification(`Language set to: ${language}`);
    }

    async executeCode() {
        try {
            const prompt = document.getElementById('codePrompt')?.value;
            
            if (!prompt) {
                this.showNotification('Please enter code requirements', 'error');
                return;
            }

            const result = await API.generateCode(
                prompt, 
                this.currentMode || 'generate',
                this.currentLanguage || 'python'
            );
            
            this.showNotification('Code generated successfully');
            // You might want to show the code in the modal or copy to clipboard
            modalHandler.close();
        } catch (error) {
            this.showNotification('Code generation failed', 'error');
        }
    }

    // Image Generation
    setImageStyle(style) {
        this.currentStyle = style;
        this.showNotification(`Style set to: ${style}`);
    }

    async generateImage() {
        try {
            const prompt = document.getElementById('imagePrompt')?.value;
            
            if (!prompt) {
                this.showNotification('Please describe the image', 'error');
                return;
            }

            const result = await API.generateImage(prompt, this.currentStyle || 'realistic');
            this.showNotification('Image generation started');
            modalHandler.close();
        } catch (error) {
            this.showNotification('Image generation failed', 'error');
        }
    }

    // System Control
    async systemControl(type) {
        try {
            const result = await API.systemControl(type);
            this.showNotification(`System: ${type} control opened`);
            modalHandler.close();
        } catch (error) {
            this.showNotification('System control failed', 'error');
        }
    }

    // Automation
    async runAutomation(type) {
        try {
            const result = await API.runAutomation(type);
            this.showNotification(`Automation: ${type} started`);
            modalHandler.close();
        } catch (error) {
            this.showNotification('Automation failed', 'error');
        }
    }

    createAutomation() {
        this.showNotification('Automation creator coming soon');
    }

    // Notification System
    showNotification(message, type = 'success') {
        // Create notification element
        const notification = document.createElement('div');
        notification.style.cssText = `
            position: fixed;
            top: 100px;
            left: 50%;
            transform: translateX(-50%);
            background: ${type === 'error' ? 'rgba(255, 0, 0, 0.2)' : 'rgba(0, 255, 255, 0.2)'};
            border: 2px solid ${type === 'error' ? '#f00' : '#0ff'};
            color: ${type === 'error' ? '#f00' : '#0ff'};
            padding: 15px 30px;
            font-family: 'Courier New', monospace;
            letter-spacing: 2px;
            z-index: 9999;
            box-shadow: 0 0 30px ${type === 'error' ? 'rgba(255, 0, 0, 0.6)' : 'rgba(0, 255, 255, 0.6)'};
            animation: slideDown 0.3s ease;
        `;
        notification.textContent = message.toUpperCase();
        
        document.body.appendChild(notification);
        
        // Remove after 3 seconds
        setTimeout(() => {
            notification.style.animation = 'slideUp 0.3s ease';
            setTimeout(() => notification.remove(), 300);
        }, 3000);
    }
}

// Add notification animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideDown {
        from {
            transform: translate(-50%, -100px);
            opacity: 0;
        }
        to {
            transform: translate(-50%, 0);
            opacity: 1;
        }
    }
    
    @keyframes slideUp {
        from {
            transform: translate(-50%, 0);
            opacity: 1;
        }
        to {
            transform: translate(-50%, -100px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Initialize command handler
const commandHandler = new CommandHandler();
