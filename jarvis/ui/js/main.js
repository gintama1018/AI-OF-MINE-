// ==========================================
// ANANYA UI - Main Initializer
// ==========================================

console.log(`
    ╔═══════════════════════════════════════╗
    ║                                       ║
    ║       ANANYA NEURAL INTERFACE         ║
    ║              v3.0                     ║
    ║                                       ║
    ║    Advanced AI Assistant System       ║
    ║                                       ║
    ╚═══════════════════════════════════════╝
`);

// Show loading animation
function showLoadingAnimation() {
    const loader = document.createElement('div');
    loader.id = 'systemLoader';
    loader.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: #000000;
        z-index: 99999;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: #00ffff;
        font-family: Orbitron, monospace;
    `;
    
    loader.innerHTML = `
        <div style="position: relative; width: 200px; height: 200px;">
            <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 60px; height: 60px; background: radial-gradient(circle, #00ffff, #0088ff); border-radius: 50%; box-shadow: 0 0 40px #00ffff, 0 0 80px #00ffff; animation: loaderPulse 2s ease-in-out infinite;"></div>
            <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 120px; height: 120px; border: 2px solid rgba(0, 255, 255, 0.5); border-radius: 50%; animation: loaderRotate 3s linear infinite;"></div>
            <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 180px; height: 180px; border: 2px solid rgba(0, 255, 255, 0.3); border-radius: 50%; animation: loaderRotate 5s linear infinite reverse;"></div>
        </div>
        <div style="margin-top: 40px; font-size: 24px; letter-spacing: 4px; animation: textGlow 2s ease-in-out infinite;">ANANYA</div>
        <div style="margin-top: 10px; font-size: 14px; opacity: 0.7; animation: textGlow 2s ease-in-out infinite 0.5s;">Initializing AI Systems...</div>
    `;
    
    document.body.appendChild(loader);
}

function hideLoadingAnimation() {
    try {
        const loader = document.getElementById('systemLoader');
        if (loader) {
            loader.style.animation = 'fadeOut 0.5s ease-out forwards';
            setTimeout(() => {
                if (loader.parentNode) {
                    loader.remove();
                }
            }, 500);
        }
    } catch (error) {
        console.error('Error hiding loader:', error);
        // Force remove loader if error occurs
        const loader = document.getElementById('systemLoader');
        if (loader && loader.parentNode) {
            loader.parentNode.removeChild(loader);
        }
    }
}

// Global initialization
document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Initializing ANANYA UI...');
    
    showLoadingAnimation();
    
    setTimeout(() => {
        try {
            console.log('🔧 Starting feature initialization...');
            
            // Initialize parallax if handler exists
            if (typeof ParallaxHandler !== 'undefined') {
                console.log('✅ Initializing Parallax...');
                const parallax = new ParallaxHandler();
                parallax.init();
                window.parallaxHandler = parallax;
            } else {
                console.warn('⚠️ ParallaxHandler not found');
            }
            
            // Initialize Universe Manager
            if (typeof UniverseManager !== 'undefined') {
                console.log('✅ Initializing Universe Manager...');
                const universeManager = new UniverseManager();
                universeManager.init();
                window.universeManager = universeManager;
            } else {
                console.warn('⚠️ UniverseManager not found - Check if universe-manager.js loaded');
            }
            
            // Initialize Predictive AI
            if (typeof PredictiveAI !== 'undefined') {
                console.log('✅ Initializing Predictive AI...');
                const predictiveAI = new PredictiveAI();
                predictiveAI.init();
                window.predictiveAI = predictiveAI;
            } else {
                console.warn('⚠️ PredictiveAI not found - Check if predictive-ai.js loaded');
            }
            
            // Initialize Analytics Dashboard
            if (typeof AnalyticsDashboard !== 'undefined') {
                console.log('✅ Initializing Analytics...');
                const analyticsDashboard = new AnalyticsDashboard();
                analyticsDashboard.init();
                window.analyticsDashboard = analyticsDashboard;
            } else {
                console.warn('⚠️ AnalyticsDashboard not found - Check if analytics.js loaded');
            }
            
            // Initialize Quick Win Features
            if (typeof QuickWinFeatures !== 'undefined') {
                console.log('✅ Initializing Quick Features...');
                const quickWinFeatures = new QuickWinFeatures();
                quickWinFeatures.init();
                window.quickWinFeatures = quickWinFeatures;
            } else {
                console.warn('⚠️ QuickWinFeatures not found - Check if quick-win-features.js loaded');
            }
            
            console.log('✅ Core systems initialized');
            console.log('💡 Click the Arc Reactor to enter Control Center');
            console.log('🎤 Click mic or type commands to interact');
            
        } catch (error) {
            console.error('❌ Error during initialization:', error);
        } finally {
            // Always hide loading screen, even if there are errors
            hideLoadingAnimation();
        }
    }, 1500);
});

// Add loader animations
const loaderStyle = document.createElement('style');
loaderStyle.textContent = `
    @keyframes loaderPulse {
        0%, 100% { transform: translate(-50%, -50%) scale(1); opacity: 1; }
        50% { transform: translate(-50%, -50%) scale(1.2); opacity: 0.8; }
    }
    
    @keyframes loaderRotate {
        from { transform: translate(-50%, -50%) rotate(0deg); }
        to { transform: translate(-50%, -50%) rotate(360deg); }
    }
    
    @keyframes textGlow {
        0%, 100% { opacity: 1; text-shadow: 0 0 10px #00ffff; }
        50% { opacity: 0.7; text-shadow: 0 0 20px #00ffff, 0 0 30px #00ffff; }
    }
    
    @keyframes fadeOut {
        from { opacity: 1; }
        to { opacity: 0; }
    }
`;
document.head.appendChild(loaderStyle);

// Global keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + K - Focus command input
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        document.getElementById('commandInput').focus();
    }
    
    // Ctrl/Cmd + Space - Toggle voice input
    if ((e.ctrlKey || e.metaKey) && e.key === ' ') {
        e.preventDefault();
        commandHandler.toggleVoiceInput();
    }
    
    // Ctrl/Cmd + Enter - Open control center
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        if (!document.getElementById('controlCenter').classList.contains('active')) {
            reactorHandler.activateControlCenter();
        }
    }
});

// Global error handler
window.addEventListener('error', (e) => {
    console.error('Application Error:', e.error);
});

// Prevent default context menu
document.addEventListener('contextmenu', (e) => {
    e.preventDefault();
});

// Export for debugging
window.ANANYA = {
    version: '3.0',
    api: API,
    handlers: {
        cursor: () => cursorHandler,
        reactor: () => reactorHandler,
        controlCenter: () => controlCenterHandler,
        modal: () => modalHandler,
        command: () => commandHandler
    },
    debug: {
        testConnection: async () => {
            try {
                const stats = await API.getSystemStats();
                console.log('✅ Connection successful:', stats);
                return stats;
            } catch (error) {
                console.error('❌ Connection failed:', error);
                return null;
            }
        },
        openControlCenter: () => reactorHandler.activateControlCenter(),
        closeControlCenter: () => reactorHandler.deactivateControlCenter(),
        openModal: (type) => modalHandler.open(type),
        closeModal: () => modalHandler.close()
    }
};

console.log('💻 Debug tools available via window.ANANYA');
console.log('📝 Try: ANANYA.debug.testConnection()');
