// ============================================
// ANALYTICS DASHBOARD
// ============================================

class AnalyticsDashboard {
    constructor() {
        this.stats = {
            commandsToday: 0,
            commandsTotal: 0,
            timeSaved: 0, // in minutes
            successRate: 100,
            mostUsedCommands: [],
            categoryUsage: {},
            dailyActivity: [],
            achievements: []
        };
        
        this.categories = [
            'System', 'Browser', 'Music', 'AI', 'Files', 
            'Communication', 'Automation', 'Gaming', 'Other'
        ];
    }

    init() {
        console.log('📊 Initializing Analytics Dashboard...');
        this.loadStats();
        this.startTracking();
        console.log('✅ Analytics Dashboard Ready');
    }

    trackCommand(command, success = true, timeSaved = 30) {
        // Update stats
        this.stats.commandsToday++;
        this.stats.commandsTotal++;
        this.stats.timeSaved += timeSaved; // seconds saved
        
        // Update success rate
        const totalAttempts = this.stats.commandsTotal;
        const successCount = Math.round(totalAttempts * (this.stats.successRate / 100));
        this.stats.successRate = ((successCount + (success ? 1 : 0)) / totalAttempts) * 100;
        
        // Track most used commands
        const existingCommand = this.stats.mostUsedCommands.find(c => c.command === command);
        if (existingCommand) {
            existingCommand.count++;
        } else {
            this.stats.mostUsedCommands.push({ command, count: 1 });
        }
        
        // Sort and keep top 10
        this.stats.mostUsedCommands.sort((a, b) => b.count - a.count);
        this.stats.mostUsedCommands = this.stats.mostUsedCommands.slice(0, 10);
        
        // Track category
        const category = this.categorizeCommand(command);
        this.stats.categoryUsage[category] = (this.stats.categoryUsage[category] || 0) + 1;
        
        // Track daily activity
        const today = new Date().toDateString();
        const todayEntry = this.stats.dailyActivity.find(d => d.date === today);
        if (todayEntry) {
            todayEntry.commands++;
        } else {
            this.stats.dailyActivity.push({ date: today, commands: 1 });
        }
        
        // Keep last 30 days
        this.stats.dailyActivity = this.stats.dailyActivity.slice(-30);
        
        // Check for achievements
        this.checkAchievements();
        
        // Save
        this.saveStats();
    }

    categorizeCommand(command) {
        const lower = command.toLowerCase();
        
        if (lower.includes('open') || lower.includes('close') || lower.includes('volume')) return 'System';
        if (lower.includes('youtube') || lower.includes('gmail') || lower.includes('chrome')) return 'Browser';
        if (lower.includes('play') || lower.includes('music') || lower.includes('spotify')) return 'Music';
        if (lower.includes('translate') || lower.includes('summarize') || lower.includes('define')) return 'AI';
        if (lower.includes('file') || lower.includes('folder') || lower.includes('organize')) return 'Files';
        if (lower.includes('whatsapp') || lower.includes('email') || lower.includes('message')) return 'Communication';
        if (lower.includes('automation') || lower.includes('workflow')) return 'Automation';
        if (lower.includes('game') || lower.includes('gaming')) return 'Gaming';
        
        return 'Other';
    }

    checkAchievements() {
        const achievements = [
            { id: 'first_command', name: 'First Steps', desc: 'Execute your first command', condition: () => this.stats.commandsTotal >= 1 },
            { id: 'power_user', name: 'Power User', desc: 'Execute 100 commands', condition: () => this.stats.commandsTotal >= 100 },
            { id: 'automation_master', name: 'Automation Master', desc: 'Execute 1000 commands', condition: () => this.stats.commandsTotal >= 1000 },
            { id: 'time_saver', name: 'Time Saver', desc: 'Save 1 hour of time', condition: () => this.stats.timeSaved >= 3600 },
            { id: 'efficiency_expert', name: 'Efficiency Expert', desc: 'Save 10 hours of time', condition: () => this.stats.timeSaved >= 36000 },
            { id: 'streak_7', name: 'Week Warrior', desc: 'Use ANANYA for 7 days straight', condition: () => this.stats.dailyActivity.length >= 7 },
            { id: 'perfect_day', name: 'Perfect Day', desc: 'Execute 50 commands in one day', condition: () => this.stats.commandsToday >= 50 },
            { id: 'explorer', name: 'Explorer', desc: 'Try all command categories', condition: () => Object.keys(this.stats.categoryUsage).length >= 8 }
        ];
        
        achievements.forEach(achievement => {
            if (achievement.condition() && !this.stats.achievements.includes(achievement.id)) {
                this.stats.achievements.push(achievement.id);
                this.showAchievementUnlocked(achievement);
            }
        });
    }

    showAchievementUnlocked(achievement) {
        const toast = document.createElement('div');
        toast.className = 'achievement-toast';
        toast.innerHTML = `
            <div class="achievement-icon">🏆</div>
            <div class="achievement-content">
                <div class="achievement-title">Achievement Unlocked!</div>
                <div class="achievement-name">${achievement.name}</div>
                <div class="achievement-desc">${achievement.desc}</div>
            </div>
        `;
        
        document.body.appendChild(toast);
        
        setTimeout(() => toast.remove(), 5000);
    }

    showDashboard() {
        const modal = document.getElementById('modal');
        const content = document.getElementById('modalContent');
        
        if (!modal || !content) return;
        
        const timeSavedHours = (this.stats.timeSaved / 3600).toFixed(1);
        const timeSavedMinutes = Math.floor((this.stats.timeSaved % 3600) / 60);
        
        content.innerHTML = `
            <button class="close-btn" onclick="modalHandler.closeModal()">×</button>
            <h2 style="color: var(--primary-color); text-align: center; margin-bottom: 30px;">
                📊 ANALYTICS DASHBOARD
            </h2>
            
            <!-- Key Metrics -->
            <div class="analytics-metrics">
                <div class="metric-card">
                    <div class="metric-value">${this.stats.commandsToday}</div>
                    <div class="metric-label">Commands Today</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">${this.stats.commandsTotal}</div>
                    <div class="metric-label">Total Commands</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">${timeSavedHours}h ${timeSavedMinutes}m</div>
                    <div class="metric-label">Time Saved</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">${this.stats.successRate.toFixed(1)}%</div>
                    <div class="metric-label">Success Rate</div>
                </div>
            </div>
            
            <!-- Most Used Commands -->
            <div class="analytics-section">
                <h3>🔥 Most Used Commands</h3>
                <div class="command-list">
                    ${this.stats.mostUsedCommands.slice(0, 5).map((cmd, i) => `
                        <div class="command-item">
                            <span class="command-rank">#${i + 1}</span>
                            <span class="command-text">${cmd.command}</span>
                            <span class="command-count">${cmd.count}×</span>
                        </div>
                    `).join('')}
                </div>
            </div>
            
            <!-- Category Usage -->
            <div class="analytics-section">
                <h3>📈 Category Usage</h3>
                <div class="category-chart">
                    ${this.renderCategoryChart()}
                </div>
            </div>
            
            <!-- Daily Activity -->
            <div class="analytics-section">
                <h3>📅 Activity (Last 7 Days)</h3>
                <div class="activity-chart">
                    ${this.renderActivityChart()}
                </div>
            </div>
            
            <!-- Achievements -->
            <div class="analytics-section">
                <h3>🏆 Achievements (${this.stats.achievements.length}/8)</h3>
                <div class="achievements-grid">
                    ${this.renderAchievements()}
                </div>
            </div>
            
            <!-- Actions -->
            <div class="analytics-actions">
                <button onclick="analyticsDashboard.exportData()" class="analytics-btn">
                    📥 Export Data
                </button>
                <button onclick="analyticsDashboard.resetToday()" class="analytics-btn">
                    🔄 Reset Today
                </button>
                <button onclick="analyticsDashboard.clearAll()" class="analytics-btn danger">
                    🗑️ Clear All
                </button>
            </div>
        `;
        
        modal.classList.add('active');
    }

    renderCategoryChart() {
        const total = Object.values(this.stats.categoryUsage).reduce((a, b) => a + b, 0);
        const sorted = Object.entries(this.stats.categoryUsage)
            .sort(([, a], [, b]) => b - a)
            .slice(0, 5);
        
        return sorted.map(([category, count]) => {
            const percentage = ((count / total) * 100).toFixed(1);
            return `
                <div class="category-bar">
                    <div class="category-label">${category}</div>
                    <div class="category-progress">
                        <div class="category-fill" style="width: ${percentage}%"></div>
                    </div>
                    <div class="category-percent">${percentage}%</div>
                </div>
            `;
        }).join('');
    }

    renderActivityChart() {
        const last7Days = this.stats.dailyActivity.slice(-7);
        const maxCommands = Math.max(...last7Days.map(d => d.commands), 1);
        
        return last7Days.map(day => {
            const height = (day.commands / maxCommands) * 100;
            const date = new Date(day.date);
            const dayName = date.toLocaleDateString('en-US', { weekday: 'short' });
            
            return `
                <div class="activity-bar">
                    <div class="activity-fill" style="height: ${height}%"></div>
                    <div class="activity-count">${day.commands}</div>
                    <div class="activity-day">${dayName}</div>
                </div>
            `;
        }).join('');
    }

    renderAchievements() {
        const allAchievements = [
            { id: 'first_command', name: 'First Steps', icon: '🚀' },
            { id: 'power_user', name: 'Power User', icon: '⚡' },
            { id: 'automation_master', name: 'Automation Master', icon: '🤖' },
            { id: 'time_saver', name: 'Time Saver', icon: '⏰' },
            { id: 'efficiency_expert', name: 'Efficiency Expert', icon: '🎯' },
            { id: 'streak_7', name: 'Week Warrior', icon: '🔥' },
            { id: 'perfect_day', name: 'Perfect Day', icon: '⭐' },
            { id: 'explorer', name: 'Explorer', icon: '🗺️' }
        ];
        
        return allAchievements.map(achievement => {
            const unlocked = this.stats.achievements.includes(achievement.id);
            return `
                <div class="achievement-badge ${unlocked ? 'unlocked' : 'locked'}">
                    <div class="achievement-badge-icon">${unlocked ? achievement.icon : '🔒'}</div>
                    <div class="achievement-badge-name">${achievement.name}</div>
                </div>
            `;
        }).join('');
    }

    resetToday() {
        if (confirm('Reset today\'s stats?')) {
            this.stats.commandsToday = 0;
            this.saveStats();
            this.showDashboard();
        }
    }

    clearAll() {
        if (confirm('Clear ALL analytics data? This cannot be undone!')) {
            this.stats = {
                commandsToday: 0,
                commandsTotal: 0,
                timeSaved: 0,
                successRate: 100,
                mostUsedCommands: [],
                categoryUsage: {},
                dailyActivity: [],
                achievements: []
            };
            this.saveStats();
            this.showDashboard();
        }
    }

    exportData() {
        const dataStr = JSON.stringify(this.stats, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        
        const link = document.createElement('a');
        link.href = url;
        link.download = `ananya-analytics-${new Date().toISOString().split('T')[0]}.json`;
        link.click();
        
        URL.revokeObjectURL(url);
    }

    startTracking() {
        // Reset daily counter at midnight
        setInterval(() => {
            const now = new Date();
            if (now.getHours() === 0 && now.getMinutes() === 0) {
                this.stats.commandsToday = 0;
                this.saveStats();
            }
        }, 60000); // Check every minute
    }

    saveStats() {
        localStorage.setItem('ananya_analytics', JSON.stringify(this.stats));
    }

    loadStats() {
        const saved = localStorage.getItem('ananya_analytics');
        if (saved) {
            this.stats = { ...this.stats, ...JSON.parse(saved) };
        }
    }
}

// Export for use in main.js
window.AnalyticsDashboard = AnalyticsDashboard;
