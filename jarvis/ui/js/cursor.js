// ==========================================
// ANANYA UI - Cursor Handler (Modern)
// ==========================================

class CursorHandler {
    constructor() {
        this.cursor = document.getElementById('cursor');
        this.init();
    }

    init() {
        console.log('🔧 Cursor Handler: Initializing...');
        
        if (!this.cursor) {
            console.error('❌ Cursor element not found!');
            return;
        }

        // Track mouse movement
        document.addEventListener('mousemove', (e) => {
            this.cursor.style.left = e.clientX - 6 + 'px'; // Center the 12px cursor
            this.cursor.style.top = e.clientY - 6 + 'px';
        });

        // Add hover effects to interactive elements
        this.addHoverEffects();
        
        console.log('✅ Cursor Handler: Ready');
    }

    addHoverEffects() {
        const interactiveElements = [
            '.command-input', '.mic-button', '.reactor-container',
            '.close-btn', '.feature-card', '.control-nav-item',
            'button', 'a', 'input', '[onclick]'
        ];

        interactiveElements.forEach(selector => {
            document.querySelectorAll(selector).forEach(el => {
                el.addEventListener('mouseenter', () => {
                    this.cursor.classList.add('hover');
                });
                el.addEventListener('mouseleave', () => {
                    this.cursor.classList.remove('hover');
                });
            });
        });
    }

    refresh() {
        // Refresh hover effects for dynamically added elements
        this.addHoverEffects();
    }
}

// Initialize cursor handler
const cursorHandler = new CursorHandler();
