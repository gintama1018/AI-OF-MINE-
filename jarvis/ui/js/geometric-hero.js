// ==========================================
// GEOMETRIC LANDING HERO - Vanilla JS
// ==========================================

class GeometricHero {
    constructor(containerId, options = {}) {
        this.container = document.getElementById(containerId);
        if (!this.container) {
            console.error(`Container with id ${containerId} not found`);
            return;
        }
        
        this.options = {
            badge: options.badge || 'ANANYA AI',
            title1: options.title1 || 'Elevate Your Digital Vision',
            title2: options.title2 || 'Crafting Exceptional Experiences',
            description: options.description || 'Crafting exceptional digital experiences through innovative design and cutting-edge technology.',
        };
        
        this.shapes = [];
        this.animationFrameId = null;
        
        this.init();
    }
    
    init() {
        this.render();
        this.animateShapes();
        this.setupIntersectionObserver();
    }
    
    render() {
        this.container.innerHTML = `
            <div class="hero-geometric">
                <!-- Animated Background Shapes -->
                <div class="hero-shapes">
                    <div class="elegant-shape shape-1"></div>
                    <div class="elegant-shape shape-2"></div>
                    <div class="elegant-shape shape-3"></div>
                    <div class="elegant-shape shape-4"></div>
                    <div class="elegant-shape shape-5"></div>
                </div>
                
                <!-- Content -->
                <div class="hero-content">
                    <!-- Badge -->
                    <div class="hero-badge">
                        <span class="badge-dot"></span>
                        <span class="badge-text">${this.options.badge}</span>
                    </div>
                    
                    <!-- Title -->
                    <div class="hero-title-wrapper">
                        <h1 class="hero-title">
                            <span class="title-line title-line-1">${this.options.title1}</span>
                            <span class="title-gradient-bg"></span>
                            <span class="title-line title-line-2">${this.options.title2}</span>
                        </h1>
                    </div>
                    
                    <!-- Description -->
                    <p class="hero-description">
                        ${this.options.description}
                    </p>
                </div>
                
                <!-- Scroll Indicator -->
                <div class="scroll-indicator">
                    <div class="scroll-line"></div>
                </div>
            </div>
        `;
    }
    
    animateShapes() {
        const shapes = this.container.querySelectorAll('.elegant-shape');
        let time = 0;
        
        const animate = () => {
            time += 0.01;
            
            shapes.forEach((shape, index) => {
                const offset = index * 0.5;
                const x = Math.sin(time + offset) * 20;
                const y = Math.cos(time + offset) * 15;
                const rotate = Math.sin(time + offset) * 5;
                
                shape.style.transform = `translate(${x}px, ${y}px) rotate(${rotate}deg)`;
            });
            
            this.animationFrameId = requestAnimationFrame(animate);
        };
        
        animate();
    }
    
    setupIntersectionObserver() {
        const elements = this.container.querySelectorAll('.hero-badge, .title-line, .hero-description');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                }
            });
        }, { threshold: 0.1 });
        
        elements.forEach(el => observer.observe(el));
    }
    
    destroy() {
        if (this.animationFrameId) {
            cancelAnimationFrame(this.animationFrameId);
        }
    }
}

// Make available globally
window.GeometricHero = GeometricHero;
