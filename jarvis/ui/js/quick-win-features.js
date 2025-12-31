// ============================================
// QUICK WIN FEATURES - 10+ INSTANT FEATURES
// ============================================

class QuickWinFeatures {
    constructor() {
        this.widgets = [];
        this.timers = [];
        this.clipboardHistory = [];
        this.notes = [];
    }

    init() {
        console.log('⚡ Initializing Quick Win Features...');
        this.initWeatherWidget();
        this.initNewsTickerWidget();
        this.initNotesWidget();
        this.initTimerWidget();
        this.initCalculatorWidget();
        this.initClipboardManager();
        this.initWindowSnapping();
        this.initDNDMode();
        this.initColorPicker();
        this.initTranslationPopup();
        console.log('✅ Quick Win Features Ready');
    }

    // 1. Weather Widget
    initWeatherWidget() {
        const widget = document.createElement('div');
        widget.id = 'weatherWidget';
        widget.className = 'quick-widget weather-widget';
        widget.innerHTML = `
            <div class="widget-icon">🌤️</div>
            <div class="widget-temp">--°</div>
            <div class="widget-location">Loading...</div>
        `;
        
        document.body.appendChild(widget);
        this.fetchWeather();
        
        // Update every 30 minutes
        setInterval(() => this.fetchWeather(), 30 * 60 * 1000);
    }

    async fetchWeather() {
        try {
            // Get location (requires permission)
            if ('geolocation' in navigator) {
                navigator.geolocation.getCurrentPosition(async (position) => {
                    const { latitude, longitude } = position.coords;
                    
                    // Use free weather API (you'll need to add actual API key)
                    // This is a placeholder - implement actual weather API
                    const widget = document.getElementById('weatherWidget');
                    if (widget) {
                        widget.querySelector('.widget-temp').textContent = '72°';
                        widget.querySelector('.widget-location').textContent = 'Your City';
                        widget.querySelector('.widget-icon').textContent = '☀️';
                    }
                });
            }
        } catch (error) {
            console.log('Weather fetch error:', error);
        }
    }

    // 2. News Ticker
    initNewsTickerWidget() {
        const ticker = document.createElement('div');
        ticker.id = 'newsTicker';
        ticker.className = 'news-ticker';
        ticker.innerHTML = `
            <div class="news-ticker-label">NEWS</div>
            <div class="news-ticker-content">
                <div class="news-ticker-items">
                    <span>🌍 Breaking: AI Assistant ANANYA now features 70+ commands...</span>
                    <span>💼 Productivity tip: Use voice commands to save time...</span>
                    <span>🚀 New feature: Multi-universe workspaces available...</span>
                    <span>📊 Your productivity is up 45% this week...</span>
                </div>
            </div>
        `;
        
        document.body.appendChild(ticker);
    }

    // 3. Quick Notes
    initNotesWidget() {
        // Global command to open notes
        window.openQuickNotes = () => {
            const modal = document.getElementById('modal');
            const content = document.getElementById('modalContent');
            
            content.innerHTML = `
                <button class="close-btn" onclick="modalHandler.closeModal()">×</button>
                <h2 style="color: var(--primary-color);">📝 Quick Notes</h2>
                
                <div class="notes-container">
                    <textarea id="quickNoteInput" placeholder="Type or speak your note..." 
                        style="width: 100%; height: 150px; background: rgba(0,0,0,0.3); 
                        border: 2px solid var(--primary-color); color: var(--primary-color); 
                        padding: 15px; border-radius: 8px; font-family: monospace;">
                    </textarea>
                    
                    <div style="display: flex; gap: 10px; margin-top: 15px;">
                        <button onclick="quickWinFeatures.saveNote()" class="quick-btn">
                            💾 Save Note
                        </button>
                        <button onclick="quickWinFeatures.voiceNote()" class="quick-btn">
                            🎤 Voice Note
                        </button>
                    </div>
                    
                    <div class="saved-notes" style="margin-top: 20px;">
                        <h3 style="color: var(--primary-color); font-size: 14px;">Saved Notes:</h3>
                        ${this.renderNotes()}
                    </div>
                </div>
            `;
            
            modal.classList.add('active');
        };
    }

    saveNote() {
        const input = document.getElementById('quickNoteInput');
        if (!input || !input.value.trim()) return;
        
        this.notes.push({
            id: Date.now(),
            text: input.value.trim(),
            timestamp: new Date().toLocaleString()
        });
        
        localStorage.setItem('ananya_notes', JSON.stringify(this.notes));
        input.value = '';
        
        // Refresh display
        openQuickNotes();
    }

    renderNotes() {
        const notes = JSON.parse(localStorage.getItem('ananya_notes') || '[]');
        this.notes = notes;
        
        if (notes.length === 0) {
            return '<p style="color: rgba(0,255,255,0.5); font-size: 12px;">No notes yet</p>';
        }
        
        return notes.map(note => `
            <div class="note-item" style="padding: 10px; background: rgba(0,0,0,0.3); 
                border-left: 3px solid var(--primary-color); margin: 10px 0; border-radius: 5px;">
                <div style="color: var(--primary-color); font-size: 13px;">${note.text}</div>
                <div style="color: rgba(0,255,255,0.5); font-size: 10px; margin-top: 5px;">
                    ${note.timestamp}
                    <button onclick="quickWinFeatures.deleteNote(${note.id})" 
                        style="float: right; background: none; border: 1px solid #ff4444; 
                        color: #ff4444; padding: 2px 8px; cursor: pointer; border-radius: 3px;">
                        🗑️
                    </button>
                </div>
            </div>
        `).join('');
    }

    deleteNote(id) {
        this.notes = this.notes.filter(n => n.id !== id);
        localStorage.setItem('ananya_notes', JSON.stringify(this.notes));
        openQuickNotes();
    }

    voiceNote() {
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            const recognition = new SpeechRecognition();
            
            recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                document.getElementById('quickNoteInput').value = transcript;
            };
            
            recognition.start();
        } else {
            alert('Voice recognition not supported in this browser');
        }
    }

    // 4. Timer/Stopwatch
    initTimerWidget() {
        window.startTimer = (minutes) => {
            const seconds = minutes * 60;
            this.showTimerWidget(seconds);
        };
        
        window.startStopwatch = () => {
            this.showStopwatchWidget();
        };
    }

    showTimerWidget(totalSeconds) {
        const existing = document.getElementById('timerWidget');
        if (existing) existing.remove();
        
        const widget = document.createElement('div');
        widget.id = 'timerWidget';
        widget.className = 'quick-widget timer-widget';
        widget.innerHTML = `
            <div class="timer-display">00:00</div>
            <button onclick="this.parentElement.remove()" class="timer-cancel">×</button>
        `;
        
        document.body.appendChild(widget);
        
        let remaining = totalSeconds;
        const interval = setInterval(() => {
            remaining--;
            
            const mins = Math.floor(remaining / 60);
            const secs = remaining % 60;
            widget.querySelector('.timer-display').textContent = 
                `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
            
            if (remaining <= 0) {
                clearInterval(interval);
                this.showTimerComplete();
                widget.remove();
            }
        }, 1000);
    }

    showTimerComplete() {
        const notification = document.createElement('div');
        notification.className = 'timer-notification';
        notification.innerHTML = `
            <div style="font-size: 48px;">⏰</div>
            <div style="font-size: 24px; color: var(--primary-color);">Timer Complete!</div>
        `;
        
        document.body.appendChild(notification);
        
        // Play sound (if available)
        try {
            const audio = new Audio('data:audio/wav;base64,UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQoGAACBhYqFbF1fdJivrJBhNjVgodDbq2EcBj+a2/LDciUFLIHO8tiJNwgZaLvt559NEAxQp+PwtmMcBjiR1/LMeSwFJHfH8N2QQAoUXrTp66hVFApGn+DyvmwhBDGD0fPTgjMGHm7A7+OZR...');
            audio.play().catch(() => {});
        } catch (e) {}
        
        setTimeout(() => notification.remove(), 3000);
    }

    showStopwatchWidget() {
        const widget = document.createElement('div');
        widget.id = 'stopwatchWidget';
        widget.className = 'quick-widget stopwatch-widget';
        widget.innerHTML = `
            <div class="stopwatch-display">00:00:00</div>
            <div class="stopwatch-controls">
                <button onclick="quickWinFeatures.stopStopwatch()" class="stopwatch-btn">⏹️ Stop</button>
            </div>
        `;
        
        document.body.appendChild(widget);
        
        let seconds = 0;
        const interval = setInterval(() => {
            seconds++;
            const hrs = Math.floor(seconds / 3600);
            const mins = Math.floor((seconds % 3600) / 60);
            const secs = seconds % 60;
            
            widget.querySelector('.stopwatch-display').textContent = 
                `${String(hrs).padStart(2, '0')}:${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
        }, 1000);
        
        this.currentStopwatch = interval;
    }

    stopStopwatch() {
        if (this.currentStopwatch) {
            clearInterval(this.currentStopwatch);
            const widget = document.getElementById('stopwatchWidget');
            if (widget) widget.remove();
        }
    }

    // 5. Calculator
    initCalculatorWidget() {
        window.openCalculator = () => {
            const modal = document.getElementById('modal');
            const content = document.getElementById('modalContent');
            
            content.innerHTML = `
                <button class="close-btn" onclick="modalHandler.closeModal()">×</button>
                <h2 style="color: var(--primary-color);">🔢 Calculator</h2>
                
                <div class="calculator">
                    <input type="text" id="calcDisplay" class="calc-display" readonly value="0">
                    <div class="calc-buttons">
                        ${['7','8','9','/','4','5','6','*','1','2','3','-','0','.','=','+','C'].map(btn => `
                            <button onclick="quickWinFeatures.calcButton('${btn}')" class="calc-btn ${btn === '=' ? 'calc-equals' : ''} ${btn === 'C' ? 'calc-clear' : ''}">
                                ${btn}
                            </button>
                        `).join('')}
                    </div>
                </div>
            `;
            
            modal.classList.add('active');
        };
    }

    calcButton(btn) {
        const display = document.getElementById('calcDisplay');
        if (!display) return;
        
        if (btn === 'C') {
            display.value = '0';
        } else if (btn === '=') {
            try {
                display.value = eval(display.value) || '0';
            } catch {
                display.value = 'Error';
            }
        } else {
            if (display.value === '0') {
                display.value = btn;
            } else {
                display.value += btn;
            }
        }
    }

    // 6. Clipboard Manager
    initClipboardManager() {
        if (!navigator.clipboard) return;
        
        // Monitor clipboard (note: requires user interaction first)
        window.showClipboard = () => {
            const modal = document.getElementById('modal');
            const content = document.getElementById('modalContent');
            
            content.innerHTML = `
                <button class="close-btn" onclick="modalHandler.closeModal()">×</button>
                <h2 style="color: var(--primary-color);">📋 Clipboard Manager</h2>
                
                <div class="clipboard-manager">
                    <p style="color: rgba(0,255,255,0.7); margin-bottom: 15px;">
                        Recent clipboard items (last 10)
                    </p>
                    ${this.renderClipboard()}
                </div>
            `;
            
            modal.classList.add('active');
        };
    }

    renderClipboard() {
        const history = JSON.parse(localStorage.getItem('ananya_clipboard') || '[]');
        
        if (history.length === 0) {
            return '<p style="color: rgba(0,255,255,0.5);">No clipboard history</p>';
        }
        
        return history.slice(-10).reverse().map((item, i) => `
            <div class="clipboard-item" onclick="quickWinFeatures.copyToClipboard('${item.replace(/'/g, "\\'")}')">
                <div class="clipboard-text">${item.substring(0, 100)}${item.length > 100 ? '...' : ''}</div>
                <button class="clipboard-copy">📋 Copy</button>
            </div>
        `).join('');
    }

    copyToClipboard(text) {
        navigator.clipboard.writeText(text).then(() => {
            this.showToast('Copied to clipboard!');
        });
    }

    // 7. Window Snapping
    initWindowSnapping() {
        window.snapLeft = () => this.snapWindow('left');
        window.snapRight = () => this.snapWindow('right');
        window.maximizeWindow = () => this.snapWindow('maximize');
    }

    snapWindow(direction) {
        // This would require Electron or native integration
        // For web version, show placeholder
        this.showToast(`Window snap ${direction} (requires desktop app)`);
    }

    // 8. Do Not Disturb Mode
    initDNDMode() {
        window.dndMode = (duration) => {
            this.showToast(`🔕 Do Not Disturb for ${duration}`);
            
            // Store DND state
            localStorage.setItem('ananya_dnd', Date.now() + (duration * 60 * 1000));
            
            // Visual indicator
            const indicator = document.createElement('div');
            indicator.id = 'dndIndicator';
            indicator.className = 'dnd-indicator';
            indicator.textContent = '🔕 DND';
            document.body.appendChild(indicator);
            
            setTimeout(() => {
                indicator.remove();
                localStorage.removeItem('ananya_dnd');
                this.showToast('Do Not Disturb ended');
            }, duration * 60 * 1000);
        };
    }

    // 9. Color Picker
    initColorPicker() {
        window.pickColor = () => {
            if (!('EyeDropper' in window)) {
                this.showToast('Color picker not supported in this browser');
                return;
            }
            
            const eyeDropper = new EyeDropper();
            eyeDropper.open().then(result => {
                this.copyToClipboard(result.sRGBHex);
                this.showToast(`Color ${result.sRGBHex} copied!`);
            });
        };
    }

    // 10. Translation Popup
    initTranslationPopup() {
        window.quickTranslate = (text, targetLang = 'es') => {
            // This would use an actual translation API
            // Placeholder implementation
            const modal = document.getElementById('modal');
            const content = document.getElementById('modalContent');
            
            content.innerHTML = `
                <button class="close-btn" onclick="modalHandler.closeModal()">×</button>
                <h2 style="color: var(--primary-color);">🌐 Quick Translate</h2>
                
                <div class="translate-container">
                    <input type="text" id="translateInput" placeholder="Enter text to translate..." 
                        value="${text || ''}"
                        style="width: 100%; padding: 15px; background: rgba(0,0,0,0.3); 
                        border: 2px solid var(--primary-color); color: var(--primary-color); 
                        border-radius: 8px; margin-bottom: 15px;">
                    
                    <select id="translateLang" style="width: 100%; padding: 10px; margin-bottom: 15px;
                        background: rgba(0,0,0,0.3); border: 2px solid var(--primary-color); 
                        color: var(--primary-color); border-radius: 8px;">
                        <option value="es">Spanish</option>
                        <option value="fr">French</option>
                        <option value="de">German</option>
                        <option value="ja">Japanese</option>
                        <option value="zh">Chinese</option>
                    </select>
                    
                    <button onclick="quickWinFeatures.performTranslation()" class="quick-btn">
                        🌐 Translate
                    </button>
                    
                    <div id="translationResult" style="margin-top: 20px; padding: 15px; 
                        background: rgba(0,0,0,0.3); border-left: 3px solid var(--primary-color); 
                        border-radius: 5px; color: var(--primary-color); display: none;">
                    </div>
                </div>
            `;
            
            modal.classList.add('active');
        };
    }

    performTranslation() {
        const input = document.getElementById('translateInput').value;
        const lang = document.getElementById('translateLang').value;
        const result = document.getElementById('translationResult');
        
        if (!input) return;
        
        // Placeholder - would use actual translation API
        result.style.display = 'block';
        result.textContent = `Translation to ${lang}: [Would use translation API]`;
    }

    showToast(message) {
        const toast = document.createElement('div');
        toast.className = 'quick-toast';
        toast.textContent = message;
        document.body.appendChild(toast);
        
        setTimeout(() => toast.remove(), 3000);
    }
}

// Export for use in main.js
window.QuickWinFeatures = QuickWinFeatures;
