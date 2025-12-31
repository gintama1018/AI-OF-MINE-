// ==========================================
// ANANYA UI - Arc Reactor Handler (Modern)
// ==========================================

class ReactorHandler {
    constructor() {
        this.arcReactor = document.getElementById('arcReactor');
        this.mainScreen = document.getElementById('mainScreen');
        this.controlCenter = document.getElementById('controlCenter');
        this.init();
    }

    init() {
        console.log('🔧 Reactor Handler: Initializing...');
        
        if (!this.arcReactor) {
            console.error('❌ Arc Reactor element not found!');
            return;
        }
        
        if (!this.controlCenter) {
            console.error('❌ Control Center element not found!');
            return;
        }

        // Add click handler for reactor
        this.arcReactor.addEventListener('click', (e) => {
            console.log('✅ Reactor clicked!');
            this.activateControlCenter();
        });
        
        // Add hover effect
        this.arcReactor.addEventListener('mouseenter', () => {
            this.arcReactor.style.transform = 'scale(1.05)';
        });
        
        this.arcReactor.addEventListener('mouseleave', () => {
            this.arcReactor.style.transform = 'scale(1)';
        });
        
        console.log('✅ Reactor Handler: Ready');
    }

    activateControlCenter() {
        console.log('🚀 Activating Control Center...');
        
        // Add active class to reactor for animation
        this.arcReactor.classList.add('active');
        
        // Show control center with fade in
        setTimeout(() => {
            this.controlCenter.classList.add('active');
            console.log('✅ Control Center opened');
        }, 300);
    }

    deactivateControlCenter() {
        console.log('🔒 Closing Control Center...');
        this.controlCenter.classList.remove('active');
        this.arcReactor.classList.remove('active');
    }
}

// Initialize reactor handler
const reactorHandler = new ReactorHandler();
