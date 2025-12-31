// ==========================================
// ANANYA UI - Modal Handler
// ==========================================

class ModalHandler {
    constructor() {
        this.modal = document.getElementById('modal');
        this.modalContent = document.getElementById('modalContent');
        this.init();
    }

    init() {
        // Click outside to close
        this.modal.addEventListener('click', (e) => {
            if (e.target.id === 'modal') {
                this.close();
            }
        });

        // Escape key to close
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.close();
                if (document.getElementById('controlCenter').classList.contains('active')) {
                    reactorHandler.deactivateControlCenter();
                }
            }
        });
    }

    open(type) {
        const template = this.getTemplate(type);
        if (template) {
            this.modalContent.innerHTML = `
                <div class="modal-header">
                    <div class="modal-title">${template.title}</div>
                    <button class="close-modal" onclick="modalHandler.close()">✕</button>
                </div>
                ${template.content}
            `;
            this.modal.classList.add('active');
            
            // Refresh cursor hover effects
            cursorHandler.refresh();
        }
    }

    close() {
        this.modal.classList.remove('active');
    }

    getTemplate(type) {
        const templates = {
            music: {
                title: 'MEDIA CONTROL',
                content: `
                    <input type="text" class="input-field" placeholder="SEARCH SONG OR ARTIST..." id="musicSearch">
                    <div class="list-item" onclick="commandHandler.playMusic('lofi')">
                        <div class="list-item-title">🎧 LOFI HIP HOP RADIO</div>
                        <div class="list-item-desc">24/7 beats to study/relax</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.playMusic('jazz')">
                        <div class="list-item-title">🎷 JAZZ VIBES</div>
                        <div class="list-item-desc">Smooth jazz collection</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.playMusic('focus')">
                        <div class="list-item-title">🎹 DEEP FOCUS</div>
                        <div class="list-item-desc">Ambient & instrumental</div>
                    </div>
                    <button class="btn" style="width: 100%; margin-top: 20px" onclick="commandHandler.playMusic()">▶ PLAY NOW</button>
                `
            },
            message: {
                title: 'MESSAGING SYSTEM',
                content: `
                    <input type="text" class="input-field" placeholder="RECIPIENT..." id="msgRecipient">
                    <textarea class="input-field" placeholder="MESSAGE CONTENT..." id="msgContent"></textarea>
                    <div class="btn-grid">
                        <button class="btn" onclick="commandHandler.sendMessage('whatsapp')">WHATSAPP</button>
                        <button class="btn" onclick="commandHandler.sendMessage('sms')">SMS</button>
                        <button class="btn" onclick="commandHandler.sendMessage('email')">EMAIL</button>
                    </div>
                    <button class="btn" style="width: 100%; margin-top: 20px" onclick="commandHandler.sendMessage()">✉ SEND MESSAGE</button>
                `
            },
            files: {
                title: 'FILE MANAGER',
                content: `
                    <div class="list-item" onclick="commandHandler.fileOperation('organize')">
                        <div class="list-item-title">📥 ORGANIZE DOWNLOADS</div>
                        <div class="list-item-desc">Sort by type, date, and size</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.fileOperation('duplicates')">
                        <div class="list-item-title">🔍 FIND DUPLICATES</div>
                        <div class="list-item-desc">Scan and remove duplicate files</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.fileOperation('clean')">
                        <div class="list-item-title">🧹 CLEAN TEMP FILES</div>
                        <div class="list-item-desc">Free up disk space</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.fileOperation('backup')">
                        <div class="list-item-title">💾 BACKUP FILES</div>
                        <div class="list-item-desc">Create cloud backup</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.fileOperation('smart')">
                        <div class="list-item-title">🗂️ SMART FOLDERS</div>
                        <div class="list-item-desc">Auto-organize by AI</div>
                    </div>
                `
            },
            code: {
                title: 'CODE ASSISTANT',
                content: `
                    <div class="btn-grid">
                        <button class="btn" onclick="commandHandler.setCodeMode('generate')">GENERATE</button>
                        <button class="btn" onclick="commandHandler.setCodeMode('debug')">DEBUG</button>
                        <button class="btn" onclick="commandHandler.setCodeMode('explain')">EXPLAIN</button>
                        <button class="btn" onclick="commandHandler.setCodeMode('optimize')">OPTIMIZE</button>
                    </div>
                    <textarea class="input-field" placeholder="DESCRIBE CODE REQUIREMENTS..." id="codePrompt"></textarea>
                    <div class="btn-grid">
                        <button class="btn" onclick="commandHandler.setCodeLanguage('python')">PYTHON</button>
                        <button class="btn" onclick="commandHandler.setCodeLanguage('javascript')">JAVASCRIPT</button>
                        <button class="btn" onclick="commandHandler.setCodeLanguage('react')">REACT</button>
                        <button class="btn" onclick="commandHandler.setCodeLanguage('nodejs')">NODE.JS</button>
                    </div>
                    <button class="btn" style="width: 100%" onclick="commandHandler.executeCode()">💻 GENERATE CODE</button>
                `
            },
            image: {
                title: 'AI IMAGE GENERATOR',
                content: `
                    <textarea class="input-field" placeholder="DESCRIBE IMAGE..." id="imagePrompt"></textarea>
                    <div style="margin-bottom: 20px;">
                        <div style="color: rgba(0, 255, 255, 0.7); margin-bottom: 10px; font-size: 12px; letter-spacing: 2px;">STYLE</div>
                        <div class="btn-grid">
                            <button class="btn" onclick="commandHandler.setImageStyle('realistic')">REALISTIC</button>
                            <button class="btn" onclick="commandHandler.setImageStyle('artistic')">ARTISTIC</button>
                            <button class="btn" onclick="commandHandler.setImageStyle('anime')">ANIME</button>
                            <button class="btn" onclick="commandHandler.setImageStyle('3d')">3D RENDER</button>
                            <button class="btn" onclick="commandHandler.setImageStyle('oil')">OIL PAINT</button>
                            <button class="btn" onclick="commandHandler.setImageStyle('sketch')">SKETCH</button>
                        </div>
                    </div>
                    <button class="btn" style="width: 100%" onclick="commandHandler.generateImage()">🎨 GENERATE IMAGE</button>
                `
            },
            system: {
                title: 'SYSTEM CONTROL',
                content: `
                    <div class="list-item" onclick="commandHandler.systemControl('display')">
                        <div class="list-item-title">🖥️ DISPLAY SETTINGS</div>
                        <div class="list-item-desc">Brightness, resolution, night mode</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.systemControl('sound')">
                        <div class="list-item-title">🔊 SOUND CONTROL</div>
                        <div class="list-item-desc">Volume, output device, equalizer</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.systemControl('power')">
                        <div class="list-item-title">🔋 POWER MANAGEMENT</div>
                        <div class="list-item-desc">Battery, sleep, performance mode</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.systemControl('network')">
                        <div class="list-item-title">📡 NETWORK SETTINGS</div>
                        <div class="list-item-desc">Wi-Fi, Bluetooth, VPN</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.systemControl('security')">
                        <div class="list-item-title">🔒 SECURITY</div>
                        <div class="list-item-desc">Privacy, firewall, updates</div>
                    </div>
                `
            },
            automation: {
                title: 'AUTOMATION STUDIO',
                content: `
                    <div class="list-item" onclick="commandHandler.runAutomation('morning')">
                        <div class="list-item-title">🌅 MORNING ROUTINE</div>
                        <div class="list-item-desc">Open work apps, check emails, play music</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.runAutomation('work')">
                        <div class="list-item-title">💼 WORK MODE</div>
                        <div class="list-item-desc">Focus apps, DND, block distractions</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.runAutomation('meeting')">
                        <div class="list-item-title">📞 MEETING PREP</div>
                        <div class="list-item-desc">Join call, open notes, camera check</div>
                    </div>
                    <div class="list-item" onclick="commandHandler.runAutomation('shutdown')">
                        <div class="list-item-title">🌙 SHUTDOWN SEQUENCE</div>
                        <div class="list-item-desc">Save work, backup, close apps, sleep</div>
                    </div>
                    <button class="btn" style="width: 100%; margin-top: 20px" onclick="commandHandler.createAutomation()">⚡ CREATE NEW AUTOMATION</button>
                `
            },
            analytics: {
                title: 'USAGE ANALYTICS',
                content: `
                    <div class="modal-stats-grid">
                        <div class="modal-stat-box">
                            <div class="modal-stat-number" id="cmdToday">--</div>
                            <div class="modal-stat-label">COMMANDS TODAY</div>
                        </div>
                        <div class="modal-stat-box">
                            <div class="modal-stat-number" id="successRate">--</div>
                            <div class="modal-stat-label">SUCCESS RATE</div>
                        </div>
                        <div class="modal-stat-box">
                            <div class="modal-stat-number" id="timeSaved">--</div>
                            <div class="modal-stat-label">TIME SAVED</div>
                        </div>
                        <div class="modal-stat-box">
                            <div class="modal-stat-number" id="automations">--</div>
                            <div class="modal-stat-label">AUTOMATIONS</div>
                        </div>
                    </div>
                    <div style="margin-top: 30px;">
                        <div style="color: #0ff; margin-bottom: 20px; letter-spacing: 3px; font-size: 14px;">MOST USED FEATURES</div>
                        <div class="stat-line">
                            <span class="stat-label">FILE MANAGEMENT</span>
                            <span class="stat-value">34%</span>
                        </div>
                        <div class="progress-bar" style="margin-bottom: 15px">
                            <div class="progress-fill" style="width: 34%"></div>
                        </div>
                        <div class="stat-line">
                            <span class="stat-label">MUSIC CONTROL</span>
                            <span class="stat-value">28%</span>
                        </div>
                        <div class="progress-bar" style="margin-bottom: 15px">
                            <div class="progress-fill" style="width: 28%"></div>
                        </div>
                        <div class="stat-line">
                            <span class="stat-label">MESSAGING</span>
                            <span class="stat-value">22%</span>
                        </div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 22%"></div>
                        </div>
                    </div>
                `
            }
        };

        return templates[type];
    }
}

// Initialize modal handler
const modalHandler = new ModalHandler();
