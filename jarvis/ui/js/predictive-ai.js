// ============================================
// PREDICTIVE AI SUGGESTIONS ENGINE
// ============================================

class PredictiveAI {
    constructor() {
        this.patterns = {};
        this.suggestions = [];
        this.currentContext = {};
        this.learningEnabled = true;
    }

    init() {
        console.log('🧠 Initializing Predictive AI...');
        this.loadPatterns();
        this.startContextMonitoring();
        this.createSuggestionPanel();
        this.initializeTimedSuggestions();
        console.log('✅ Predictive AI Ready');
    }

    startContextMonitoring() {
        // Monitor time of day
        setInterval(() => this.updateContext(), 60000); // Every minute
        this.updateContext();
    }

    updateContext() {
        const now = new Date();
        const hour = now.getHours();
        const day = now.getDay();
        const dayName = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'][day];
        
        this.currentContext = {
            hour,
            day,
            dayName,
            timeOfDay: this.getTimeOfDay(hour),
            isWeekend: day === 0 || day === 6,
            isWorkHours: hour >= 9 && hour <= 17 && !this.currentContext.isWeekend
        };
        
        this.generateSuggestions();
    }

    getTimeOfDay(hour) {
        if (hour >= 5 && hour < 12) return 'morning';
        if (hour >= 12 && hour < 17) return 'afternoon';
        if (hour >= 17 && hour < 21) return 'evening';
        return 'night';
    }

    generateSuggestions() {
        const { hour, timeOfDay, isWeekend, isWorkHours } = this.currentContext;
        this.suggestions = [];
        
        // Morning suggestions (5 AM - 12 PM)
        if (timeOfDay === 'morning') {
            this.suggestions.push({
                text: '☀️ Good morning! Check your calendar?',
                command: 'show calendar',
                priority: 'high',
                icon: '📅'
            });
            this.suggestions.push({
                text: '📰 Read today\'s news?',
                command: 'show news',
                priority: 'medium',
                icon: '📰'
            });
            this.suggestions.push({
                text: '☕ Play morning playlist?',
                command: 'play morning music',
                priority: 'medium',
                icon: '🎵'
            });
            if (!isWeekend) {
                this.suggestions.push({
                    text: '💼 Open work apps? (Gmail, VS Code)',
                    command: 'work mode',
                    priority: 'high',
                    icon: '💼'
                });
            }
        }
        
        // Lunch time (12 PM - 2 PM)
        if (hour >= 12 && hour < 14) {
            this.suggestions.push({
                text: '🍕 Lunch time! Order food?',
                command: 'open food delivery',
                priority: 'high',
                icon: '🍔'
            });
            this.suggestions.push({
                text: '🎵 Play relaxing music?',
                command: 'play lofi music',
                priority: 'medium',
                icon: '🎶'
            });
        }
        
        // Afternoon/Work hours (2 PM - 5 PM)
        if (hour >= 14 && hour < 17 && isWorkHours) {
            this.suggestions.push({
                text: '⚡ Boost focus mode?',
                command: 'focus mode on',
                priority: 'medium',
                icon: '🎯'
            });
            this.suggestions.push({
                text: '☕ Take a break?',
                command: 'break reminder',
                priority: 'low',
                icon: '⏸️'
            });
        }
        
        // Evening (5 PM - 9 PM)
        if (timeOfDay === 'evening') {
            this.suggestions.push({
                text: '🏠 Welcome home! Turn on lights?',
                command: 'home mode',
                priority: 'high',
                icon: '💡'
            });
            this.suggestions.push({
                text: '🎮 Gaming session?',
                command: 'gaming mode on',
                priority: 'medium',
                icon: '🎮'
            });
            this.suggestions.push({
                text: '📺 Watch something?',
                command: 'open netflix',
                priority: 'medium',
                icon: '📺'
            });
        }
        
        // Night (9 PM - 12 AM)
        if (timeOfDay === 'night') {
            this.suggestions.push({
                text: '🌙 Wind down? Play calm music?',
                command: 'play sleep music',
                priority: 'medium',
                icon: '🎵'
            });
            this.suggestions.push({
                text: '📖 Reading mode?',
                command: 'reading mode',
                priority: 'low',
                icon: '📚'
            });
        }
        
        // Late night (12 AM - 5 AM)
        if (hour >= 0 && hour < 5) {
            this.suggestions.push({
                text: '😴 Ready for bed? Lock doors?',
                command: 'sleep mode',
                priority: 'high',
                icon: '🔒'
            });
            this.suggestions.push({
                text: '⏰ Set morning alarm?',
                command: 'set alarm 7am',
                priority: 'medium',
                icon: '⏰'
            });
        }
        
        // Add pattern-based suggestions
        this.addPatternSuggestions();
        
        // Update UI
        this.updateSuggestionPanel();
    }

    addPatternSuggestions() {
        // Add suggestions based on learned patterns
        const patterns = this.getRecentPatterns();
        
        patterns.forEach(pattern => {
            if (pattern.frequency > 3) { // Used more than 3 times
                this.suggestions.push({
                    text: `🔮 You often run: ${pattern.command}`,
                    command: pattern.command,
                    priority: 'low',
                    icon: '⭐'
                });
            }
        });
    }

    createSuggestionPanel() {
        const panel = document.createElement('div');
        panel.id = 'suggestionPanel';
        panel.className = 'suggestion-panel';
        panel.innerHTML = `
            <div class="suggestion-header">
                <span class="suggestion-title">🧠 AI SUGGESTIONS</span>
                <button class="suggestion-close" onclick="document.getElementById('suggestionPanel').classList.toggle('collapsed')">−</button>
            </div>
            <div class="suggestion-content" id="suggestionContent">
                <!-- Suggestions will be inserted here -->
            </div>
        `;
        
        document.body.appendChild(panel);
    }

    updateSuggestionPanel() {
        const content = document.getElementById('suggestionContent');
        if (!content) return;
        
        // Sort by priority
        const priorityOrder = { high: 3, medium: 2, low: 1 };
        const sorted = this.suggestions.sort((a, b) => 
            priorityOrder[b.priority] - priorityOrder[a.priority]
        );
        
        // Show top 5 suggestions
        const top5 = sorted.slice(0, 5);
        
        content.innerHTML = top5.map(suggestion => `
            <div class="suggestion-item priority-${suggestion.priority}" 
                 onclick="predictiveAI.executeSuggestion('${suggestion.command}')">
                <span class="suggestion-icon">${suggestion.icon}</span>
                <span class="suggestion-text">${suggestion.text}</span>
                <span class="suggestion-arrow">→</span>
            </div>
        `).join('');
    }

    executeSuggestion(command) {
        console.log(`🧠 Executing suggestion: ${command}`);
        
        // Track this execution
        this.trackCommand(command);
        
        // Execute via command handler
        if (window.commandHandler) {
            window.commandHandler.processCommand(command);
        }
        
        // Provide feedback
        this.showFeedback('Executing suggestion...');
    }

    trackCommand(command) {
        if (!this.learningEnabled) return;
        
        const timestamp = Date.now();
        const hour = new Date().getHours();
        
        if (!this.patterns[command]) {
            this.patterns[command] = {
                command,
                executions: [],
                frequency: 0,
                hourDistribution: {}
            };
        }
        
        this.patterns[command].executions.push(timestamp);
        this.patterns[command].frequency++;
        this.patterns[command].hourDistribution[hour] = 
            (this.patterns[command].hourDistribution[hour] || 0) + 1;
        
        this.savePatterns();
    }

    getRecentPatterns() {
        const oneWeekAgo = Date.now() - (7 * 24 * 60 * 60 * 1000);
        
        return Object.values(this.patterns)
            .map(pattern => ({
                ...pattern,
                recentFrequency: pattern.executions.filter(t => t > oneWeekAgo).length
            }))
            .filter(p => p.recentFrequency > 0)
            .sort((a, b) => b.recentFrequency - a.recentFrequency);
    }

    initializeTimedSuggestions() {
        // Check every 30 minutes for new suggestions
        setInterval(() => {
            this.generateSuggestions();
            
            // Show notification for high priority suggestions
            const highPriority = this.suggestions.filter(s => s.priority === 'high');
            if (highPriority.length > 0 && this.shouldShowNotification()) {
                this.showSuggestionNotification(highPriority[0]);
            }
        }, 30 * 60 * 1000);
    }

    shouldShowNotification() {
        const lastNotification = localStorage.getItem('last_suggestion_notification');
        if (!lastNotification) return true;
        
        const hoursSince = (Date.now() - parseInt(lastNotification)) / (1000 * 60 * 60);
        return hoursSince >= 2; // Show at most every 2 hours
    }

    showSuggestionNotification(suggestion) {
        if (window.Notification && Notification.permission === 'granted') {
            new Notification('ANANYA Suggestion', {
                body: suggestion.text,
                icon: suggestion.icon
            });
        }
        
        localStorage.setItem('last_suggestion_notification', Date.now().toString());
    }

    showFeedback(message) {
        const feedback = document.createElement('div');
        feedback.className = 'suggestion-feedback';
        feedback.textContent = message;
        document.body.appendChild(feedback);
        
        setTimeout(() => feedback.remove(), 2000);
    }

    savePatterns() {
        localStorage.setItem('ananya_patterns', JSON.stringify(this.patterns));
    }

    loadPatterns() {
        const saved = localStorage.getItem('ananya_patterns');
        if (saved) {
            this.patterns = JSON.parse(saved);
        }
    }

    toggleLearning(enabled) {
        this.learningEnabled = enabled;
        console.log(`🧠 Learning ${enabled ? 'enabled' : 'disabled'}`);
    }

    clearPatterns() {
        if (confirm('Clear all learned patterns?')) {
            this.patterns = {};
            this.savePatterns();
            console.log('🧠 Patterns cleared');
        }
    }
}

// Export for use in main.js
window.PredictiveAI = PredictiveAI;
