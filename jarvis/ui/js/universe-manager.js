// ============================================
// MULTI-UNIVERSE WORKSPACE MANAGER
// ============================================

class UniverseManager {
    constructor() {
        this.currentUniverse = 'space'; // Default
        this.universes = {
            space: {
                name: 'Space',
                icon: '⭐',
                colors: {
                    primary: '#00ffff',
                    secondary: '#0088ff',
                    background: '#000000',
                    accent: '#ff00ff'
                },
                particles: {
                    color: '#00ffff',
                    count: 50,
                    speed: 'slow'
                },
                reactor: {
                    coreColor: ['#ffffff', '#00ffff', '#0088ff'],
                    ringColor: 'rgba(0, 255, 255, 0.6)',
                    glowIntensity: 'high'
                },
                ambient: {
                    sound: 'space-ambient.mp3',
                    volume: 0.3
                },
                description: 'Cosmic deep space theme with cyan energy'
            },
            ocean: {
                name: 'Ocean',
                icon: '🌊',
                colors: {
                    primary: '#00d4ff',
                    secondary: '#0088cc',
                    background: '#001a33',
                    accent: '#00ffcc'
                },
                particles: {
                    color: '#00d4ff',
                    count: 60,
                    speed: 'medium'
                },
                reactor: {
                    coreColor: ['#ffffff', '#00d4ff', '#0088cc'],
                    ringColor: 'rgba(0, 212, 255, 0.6)',
                    glowIntensity: 'medium'
                },
                ambient: {
                    sound: 'ocean-waves.mp3',
                    volume: 0.2
                },
                description: 'Calming ocean depths with flowing energy'
            },
            fire: {
                name: 'Fire',
                icon: '🔥',
                colors: {
                    primary: '#ff4400',
                    secondary: '#ff8800',
                    background: '#1a0000',
                    accent: '#ffaa00'
                },
                particles: {
                    color: '#ff6600',
                    count: 80,
                    speed: 'fast'
                },
                reactor: {
                    coreColor: ['#ffffff', '#ff4400', '#ff8800'],
                    ringColor: 'rgba(255, 68, 0, 0.6)',
                    glowIntensity: 'extreme'
                },
                ambient: {
                    sound: 'fire-crackle.mp3',
                    volume: 0.25
                },
                description: 'Intense fiery energy with high power'
            },
            forest: {
                name: 'Forest',
                icon: '🌲',
                colors: {
                    primary: '#00ff88',
                    secondary: '#00cc66',
                    background: '#001a0d',
                    accent: '#88ff44'
                },
                particles: {
                    color: '#00ff88',
                    count: 70,
                    speed: 'slow'
                },
                reactor: {
                    coreColor: ['#ffffff', '#00ff88', '#00cc66'],
                    ringColor: 'rgba(0, 255, 136, 0.6)',
                    glowIntensity: 'medium'
                },
                ambient: {
                    sound: 'forest-birds.mp3',
                    volume: 0.2
                },
                description: 'Natural forest vibes with organic energy'
            },
            sakura: {
                name: 'Sakura',
                icon: '🌸',
                colors: {
                    primary: '#ff88cc',
                    secondary: '#ff66aa',
                    background: '#1a0011',
                    accent: '#ffaadd'
                },
                particles: {
                    color: '#ff88cc',
                    count: 90,
                    speed: 'slow'
                },
                reactor: {
                    coreColor: ['#ffffff', '#ff88cc', '#ff66aa'],
                    ringColor: 'rgba(255, 136, 204, 0.6)',
                    glowIntensity: 'soft'
                },
                ambient: {
                    sound: 'zen-garden.mp3',
                    volume: 0.15
                },
                description: 'Peaceful Japanese cherry blossom theme'
            }
        };
        
        this.ambientAudio = null;
    }

    init() {
        console.log('🌌 Initializing Universe Manager...');
        this.createUniverseSwitcher();
        this.loadSavedUniverse();
        this.applyUniverse(this.currentUniverse);
        console.log('✅ Universe Manager Ready');
    }

    createUniverseSwitcher() {
        // Create universe switcher UI
        const switcher = document.createElement('div');
        switcher.id = 'universeSwitcher';
        switcher.className = 'universe-switcher';
        switcher.innerHTML = `
            <div class="universe-label">UNIVERSE</div>
            <div class="universe-options">
                ${Object.entries(this.universes).map(([key, universe]) => `
                    <div class="universe-option ${key === this.currentUniverse ? 'active' : ''}" 
                         data-universe="${key}"
                         title="${universe.description}">
                        <span class="universe-icon">${universe.icon}</span>
                        <span class="universe-name">${universe.name}</span>
                    </div>
                `).join('')}
            </div>
            <div class="universe-ambient-toggle">
                <label>
                    <input type="checkbox" id="ambientToggle" checked>
                    <span>Ambient Sound</span>
                </label>
            </div>
        `;
        
        document.body.appendChild(switcher);
        
        // Add event listeners
        document.querySelectorAll('.universe-option').forEach(option => {
            option.addEventListener('click', (e) => {
                const universe = e.currentTarget.dataset.universe;
                this.switchUniverse(universe);
            });
        });
        
        document.getElementById('ambientToggle').addEventListener('change', (e) => {
            if (e.target.checked) {
                this.playAmbientSound();
            } else {
                this.stopAmbientSound();
            }
        });
    }

    switchUniverse(universeKey, withTransition = true) {
        if (!this.universes[universeKey]) {
            console.error(`Universe ${universeKey} not found`);
            return;
        }

        console.log(`🌌 Switching to ${this.universes[universeKey].name} Universe...`);

        if (withTransition) {
            this.playTransitionEffect();
        }

        setTimeout(() => {
            this.currentUniverse = universeKey;
            this.applyUniverse(universeKey);
            this.saveUniverse(universeKey);
            this.updateSwitcherUI();
        }, withTransition ? 500 : 0);
    }

    applyUniverse(universeKey) {
        const universe = this.universes[universeKey];
        
        // Apply color scheme
        this.applyColors(universe.colors);
        
        // Update reactor appearance
        this.updateReactor(universe.reactor);
        
        // Update particles
        this.updateParticles(universe.particles);
        
        // Play ambient sound
        if (document.getElementById('ambientToggle')?.checked) {
            this.playAmbientSound();
        }
        
        // Apply background
        this.applyBackground(universe.colors.background);
        
        // Update CSS variables
        document.documentElement.style.setProperty('--universe-primary', universe.colors.primary);
        document.documentElement.style.setProperty('--universe-secondary', universe.colors.secondary);
        document.documentElement.style.setProperty('--universe-accent', universe.colors.accent);
        
        console.log(`✅ ${universe.name} Universe Applied`);
    }

    applyColors(colors) {
        // Update all cyan colors to universe colors
        const style = document.createElement('style');
        style.id = 'universe-colors';
        
        // Remove old style if exists
        const oldStyle = document.getElementById('universe-colors');
        if (oldStyle) oldStyle.remove();
        
        style.textContent = `
            :root {
                --primary-color: ${colors.primary};
                --secondary-color: ${colors.secondary};
                --accent-color: ${colors.accent};
            }
            
            body {
                background: ${colors.background} !important;
            }
            
            .cursor {
                border-color: ${colors.primary} !important;
                box-shadow: 0 0 10px ${colors.primary} !important;
            }
            
            .command-input {
                border-color: ${colors.primary} !important;
                color: ${colors.primary} !important;
                box-shadow: 0 0 20px ${colors.primary}40 !important;
            }
            
            .command-input:focus {
                box-shadow: 0 0 40px ${colors.primary}99 !important;
            }
            
            .command-input::placeholder {
                color: ${colors.primary}80 !important;
            }
            
            .mic-button {
                border-color: ${colors.primary} !important;
                color: ${colors.primary} !important;
                box-shadow: 0 0 20px ${colors.primary}40 !important;
            }
            
            .status-text,
            .cc-title {
                color: ${colors.primary} !important;
                text-shadow: 0 0 20px ${colors.primary} !important;
            }
            
            .particle {
                background: ${colors.primary} !important;
                box-shadow: 0 0 5px ${colors.primary} !important;
            }
        `;
        
        document.head.appendChild(style);
    }

    updateReactor(reactorConfig) {
        const core = document.querySelector('.reactor-core');
        const rings = document.querySelectorAll('.reactor-ring');
        
        if (core) {
            const gradient = `radial-gradient(circle at 30% 30%, 
                ${reactorConfig.coreColor[0]} 0%,
                ${reactorConfig.coreColor[1]} 20%,
                ${reactorConfig.coreColor[2]} 40%,
                ${reactorConfig.coreColor[2]} 100%)`;
            
            core.style.background = gradient;
            
            // Update glow intensity
            const glowSizes = {
                soft: '80px',
                medium: '120px',
                high: '160px',
                extreme: '200px'
            };
            
            const glowSize = glowSizes[reactorConfig.glowIntensity] || '120px';
            core.style.boxShadow = `
                0 0 ${glowSize} ${reactorConfig.coreColor[1]},
                inset 0 0 60px ${reactorConfig.coreColor[2]}
            `;
        }
        
        rings.forEach(ring => {
            ring.style.borderColor = reactorConfig.ringColor;
            ring.style.boxShadow = `
                0 0 10px ${reactorConfig.ringColor},
                inset 0 0 10px ${reactorConfig.ringColor}
            `;
        });
    }

    updateParticles(particleConfig) {
        // Update existing particles or recreate them
        if (window.parallaxHandler) {
            window.parallaxHandler.updateParticles(particleConfig);
        }
    }

    applyBackground(bgColor) {
        document.body.style.background = bgColor;
    }

    playTransitionEffect() {
        // Create quantum tunnel transition effect
        const transition = document.createElement('div');
        transition.className = 'universe-transition';
        transition.innerHTML = `
            <div class="transition-tunnel"></div>
            <div class="transition-text">SWITCHING UNIVERSE...</div>
        `;
        
        document.body.appendChild(transition);
        
        setTimeout(() => transition.remove(), 1000);
    }

    playAmbientSound() {
        const universe = this.universes[this.currentUniverse];
        
        // Stop current sound
        this.stopAmbientSound();
        
        // Create new audio (placeholder - implement actual audio loading)
        this.ambientAudio = new Audio();
        // this.ambientAudio.src = `sounds/${universe.ambient.sound}`;
        this.ambientAudio.volume = universe.ambient.volume;
        this.ambientAudio.loop = true;
        
        // Note: Audio files would need to be added
        console.log(`🔊 Playing ${universe.name} ambient sound (placeholder)`);
        // this.ambientAudio.play().catch(e => console.log('Audio play prevented:', e));
    }

    stopAmbientSound() {
        if (this.ambientAudio) {
            this.ambientAudio.pause();
            this.ambientAudio = null;
        }
    }

    updateSwitcherUI() {
        document.querySelectorAll('.universe-option').forEach(option => {
            if (option.dataset.universe === this.currentUniverse) {
                option.classList.add('active');
            } else {
                option.classList.remove('active');
            }
        });
    }

    saveUniverse(universeKey) {
        localStorage.setItem('ananya_universe', universeKey);
    }

    loadSavedUniverse() {
        const saved = localStorage.getItem('ananya_universe');
        if (saved && this.universes[saved]) {
            this.currentUniverse = saved;
        }
    }

    // Quick switch with keyboard
    nextUniverse() {
        const keys = Object.keys(this.universes);
        const currentIndex = keys.indexOf(this.currentUniverse);
        const nextIndex = (currentIndex + 1) % keys.length;
        this.switchUniverse(keys[nextIndex]);
    }

    previousUniverse() {
        const keys = Object.keys(this.universes);
        const currentIndex = keys.indexOf(this.currentUniverse);
        const prevIndex = (currentIndex - 1 + keys.length) % keys.length;
        this.switchUniverse(keys[prevIndex]);
    }
}

// Export for use in main.js
window.UniverseManager = UniverseManager;
