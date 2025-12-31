// ==========================================
// ANANYA UI - Control Center Handler (Modern)
// ==========================================

class ControlCenterHandler {
    constructor() {
        this.closeButton = document.getElementById('closeCC');
        this.commandInput = null; // Will be set after DOM loads
        this.init();
    }

    init() {
        console.log('🔧 Control Center: Initializing...');
        
        if (!this.closeButton) {
            console.error('❌ Close button not found!');
            return;
        }

        // Close button handler
        this.closeButton.addEventListener('click', () => {
            console.log('🔒 Closing Control Center...');
            reactorHandler.deactivateControlCenter();
        });
        
        // Setup feature cards click handlers
        this.setupFeatureCards();
        
        // Setup navigation
        this.setupNavigation();
        
        console.log('✅ Control Center: Ready');
    }
    
    setupFeatureCards() {
        const cards = document.querySelectorAll('.feature-card');
        
        cards.forEach(card => {
            card.addEventListener('click', () => {
                const action = card.getAttribute('data-action');
                console.log('🎯 Card clicked:', action);
                this.handleCardClick(action);
            });
        });
    }
    
    handleCardClick(action) {
        switch(action) {
            case 'analytics':
                if (window.analyticsDashboard) {
                    window.analyticsDashboard.showDashboard();
                }
                break;
            case 'notes':
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.openQuickNotes();
                }
                break;
            case 'calculator':
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.openCalculator();
                }
                break;
            case 'timer':
                if (window.quickWinFeatures) {
                    window.quickWinFeatures.startTimer(5);
                }
                break;
            case 'universe':
                // Show universe switcher
                const universeBtn = document.querySelector('.universe-switcher-btn');
                if (universeBtn) {
                    universeBtn.click();
                }
                break;
            case 'settings':
                alert('Settings coming soon!');
                break;
        }
    }
    
    setupNavigation() {
        const navItems = document.querySelectorAll('.control-nav-item');
        
        navItems.forEach(item => {
            item.addEventListener('click', () => {
                // Remove active from all
                navItems.forEach(nav => nav.classList.remove('active'));
                // Add active to clicked
                item.classList.add('active');
                
                const section = item.getAttribute('data-section');
                console.log('📂 Navigation:', section);
                // Handle navigation sections here
            });
        });
    }
}

// Initialize control center handler
const controlCenterHandler = new ControlCenterHandler();

            <div class="panel-title" style="margin-top: 40px">◢ NETWORK</div>
            <div class="stat-line">
                <span class="stat-label">STATUS</span>
                <span class="stat-value" id="networkStatus">CHECKING...</span>
            </div>
            <div class="stat-line">
                <span class="stat-label">LATENCY</span>
                <span class="stat-value" id="latency">--</span>
            </div>
            <div class="stat-line">
                <span class="stat-label">BANDWIDTH</span>
                <span class="stat-value" id="bandwidth">--</span>
            </div>

            <div class="panel-title" style="margin-top: 40px">◢ ACTIVE PROCESSES</div>
            <div class="stat-line">
                <span class="stat-label">EMAIL MONITOR</span>
                <span class="stat-value" id="emailStatus">STANDBY</span>
            </div>
            <div class="stat-line">
                <span class="stat-label">CLOUD SYNC</span>
                <span class="stat-value" id="cloudSync">READY</span>
            </div>
            <div class="stat-line">
                <span class="stat-label">SECURITY SCAN</span>
                <span class="stat-value" id="securityScan">ACTIVE</span>
            </div>
        `;
        this.systemStats.innerHTML = statsHTML;
    }

    loadQuickCommands() {
        const commands = [
            { id: 'music', icon: '♪', title: 'MEDIA CONTROL', desc: 'YouTube, Spotify, Local playback' },
            { id: 'message', icon: '✉', title: 'MESSAGING', desc: 'WhatsApp, SMS, Email' },
            { id: 'files', icon: '📁', title: 'FILE MANAGER', desc: 'Organize, backup, clean' },
            { id: 'code', icon: '💻', title: 'CODE ASSISTANT', desc: 'Generate, debug, explain' },
            { id: 'image', icon: '🎨', title: 'AI IMAGE GEN', desc: 'Create visuals with AI' },
            { id: 'system', icon: '⚙', title: 'SYSTEM CONTROL', desc: 'Display, sound, power, network' },
            { id: 'automation', icon: '⚡', title: 'AUTOMATION', desc: 'Workflows and routines' },
            { id: 'analytics', icon: '📊', title: 'ANALYTICS', desc: 'Usage stats and insights' }
        ];

        const commandsHTML = commands.map(cmd => `
            <div class="list-item" onclick="modalHandler.open('${cmd.id}')">
                <div class="list-item-title">${cmd.icon} ${cmd.title}</div>
                <div class="list-item-desc">${cmd.desc}</div>
            </div>
        `).join('');

        this.quickCommands.innerHTML = commandsHTML;
        
        // Refresh cursor hover effects for new elements
        cursorHandler.refresh();
    }

    async updateStats() {
        try {
            const stats = await API.getSystemStats();
            
            // Update CPU
            if (stats.cpu !== undefined) {
                document.getElementById('cpuUsage').textContent = `${stats.cpu}%`;
                document.getElementById('cpuProgress').style.width = `${stats.cpu}%`;
                document.getElementById('ccCpu').textContent = `${stats.cpu}%`;
            }
            
            // Update Memory
            if (stats.memory) {
                const memPercent = Math.round((stats.memory.used / stats.memory.total) * 100);
                document.getElementById('memUsage').textContent = `${stats.memory.used.toFixed(1)} / ${stats.memory.total.toFixed(1)} GB`;
                document.getElementById('memProgress').style.width = `${memPercent}%`;
                document.getElementById('ccRam').textContent = `${stats.memory.used.toFixed(1)}GB`;
            }
            
            // Update Storage
            if (stats.disk) {
                const diskPercent = Math.round((stats.disk.used / stats.disk.total) * 100);
                document.getElementById('storageUsage').textContent = `${stats.disk.free.toFixed(0)} GB FREE`;
                document.getElementById('storageProgress').style.width = `${diskPercent}%`;
            }

            // Update Network
            if (stats.network) {
                document.getElementById('networkStatus').textContent = stats.network.status || 'CONNECTED';
                document.getElementById('latency').textContent = stats.network.latency || '--';
                document.getElementById('bandwidth').textContent = stats.network.bandwidth || '--';
            }
        } catch (error) {
            console.error('Failed to update stats:', error);
        }
    }

    updateTime() {
        const now = new Date();
        const hours = String(now.getHours()).padStart(2, '0');
        const minutes = String(now.getMinutes()).padStart(2, '0');
        document.getElementById('ccTime').textContent = `${hours}:${minutes}`;
    }

    startStatsUpdate() {
        // Update time immediately and every minute
        this.updateTime();
        setInterval(() => this.updateTime(), 60000);

        // Update stats every 5 seconds
        this.updateStats();
        setInterval(() => this.updateStats(), 5000);
    }
}

// Initialize control center (will be available globally)
let controlCenterHandler;
document.addEventListener('DOMContentLoaded', () => {
    controlCenterHandler = new ControlCenterHandler();
});
