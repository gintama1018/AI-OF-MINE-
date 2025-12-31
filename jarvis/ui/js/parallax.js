// ============================================
// PARALLAX & ANIMATIONS HANDLER
// ============================================

class ParallaxHandler {
    constructor() {
        this.mouse = { x: 0, y: 0 };
        this.particles = [];
        this.arcReactor = null;
        this.parallaxContainer = null;
    }

    init() {
        console.log('🎨 Initializing Parallax Effects...');
        
        this.arcReactor = document.getElementById('arcReactor');
        this.parallaxContainer = document.getElementById('parallaxContainer');
        
        // Mouse move parallax
        document.addEventListener('mousemove', (e) => this.handleMouseMove(e));
        
        // Create floating particles
        this.createParticles();
        
        // Click ripple effect
        document.addEventListener('click', (e) => this.createRipple(e));
        
        // Arc Reactor click animation
        if (this.arcReactor) {
            this.arcReactor.addEventListener('click', () => this.reactorClickEffect());
        }
        
        // Scroll parallax (if page has scroll)
        window.addEventListener('scroll', () => this.handleScroll());
        
        // Add button click animations
        this.addButtonAnimations();
        
        console.log('✅ Parallax Effects Initialized');
    }

    handleMouseMove(e) {
        // Smooth mouse tracking
        this.mouse.x = e.clientX;
        this.mouse.y = e.clientY;
        
        // Parallax for Arc Reactor
        if (this.arcReactor) {
            const moveX = (e.clientX - window.innerWidth / 2) * 0.02;
            const moveY = (e.clientY - window.innerHeight / 2) * 0.02;
            
            requestAnimationFrame(() => {
                this.arcReactor.style.transform = `
                    translate(calc(-50% + ${moveX}px), calc(-50% + ${moveY}px))
                `;
            });
        }

        // Move particles based on mouse
        this.particles.forEach((particle, index) => {
            const speed = (index % 3 + 1) * 0.05;
            const distX = (e.clientX - particle.x) * speed;
            const distY = (e.clientY - particle.y) * speed;
            
            particle.element.style.transform = `translate(${distX}px, ${distY}px)`;
        });
    }

    handleScroll() {
        const scrollY = window.scrollY;
        
        // Parallax background grid
        if (document.body) {
            document.body.style.backgroundPositionY = `${scrollY * 0.5}px`;
        }
    }

    createParticles() {
        if (!this.parallaxContainer) return;
        
        const particleCount = 50;
        
        for (let i = 0; i < particleCount; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            
            // Random position
            const x = Math.random() * window.innerWidth;
            const y = Math.random() * window.innerHeight;
            
            particle.style.left = `${x}px`;
            particle.style.top = `${y}px`;
            
            // Random animation delay
            particle.style.animationDelay = `${Math.random() * 15}s`;
            
            // Random animation duration
            particle.style.animationDuration = `${10 + Math.random() * 10}s`;
            
            // Random size
            const size = 1 + Math.random() * 2;
            particle.style.width = `${size}px`;
            particle.style.height = `${size}px`;
            
            this.parallaxContainer.appendChild(particle);
            
            this.particles.push({
                element: particle,
                x: x,
                y: y
            });
        }
    }

    createRipple(e) {
        const ripple = document.createElement('div');
        ripple.style.position = 'fixed';
        ripple.style.left = `${e.clientX}px`;
        ripple.style.top = `${e.clientY}px`;
        ripple.style.width = '0px';
        ripple.style.height = '0px';
        ripple.style.borderRadius = '50%';
        ripple.style.border = '2px solid rgba(0, 255, 255, 0.5)';
        ripple.style.transform = 'translate(-50%, -50%)';
        ripple.style.pointerEvents = 'none';
        ripple.style.zIndex = '9998';
        ripple.style.animation = 'rippleExpand 0.6s ease-out forwards';
        
        document.body.appendChild(ripple);
        
        // Add keyframe animation dynamically
        if (!document.getElementById('rippleAnimation')) {
            const style = document.createElement('style');
            style.id = 'rippleAnimation';
            style.textContent = `
                @keyframes rippleExpand {
                    0% {
                        width: 0px;
                        height: 0px;
                        opacity: 1;
                    }
                    100% {
                        width: 100px;
                        height: 100px;
                        opacity: 0;
                    }
                }
            `;
            document.head.appendChild(style);
        }
        
        setTimeout(() => ripple.remove(), 600);
    }

    reactorClickEffect() {
        if (!this.arcReactor) return;
        
        // Energy burst effect
        const burstCount = 20;
        
        for (let i = 0; i < burstCount; i++) {
            const burst = document.createElement('div');
            burst.style.position = 'fixed';
            burst.style.left = '50%';
            burst.style.top = '50%';
            burst.style.width = '4px';
            burst.style.height = '4px';
            burst.style.background = '#00ffff';
            burst.style.borderRadius = '50%';
            burst.style.boxShadow = '0 0 10px #00ffff';
            burst.style.pointerEvents = 'none';
            burst.style.zIndex = '9998';
            
            const angle = (360 / burstCount) * i;
            const distance = 150;
            const duration = 0.8;
            
            burst.style.animation = `burstOut${i} ${duration}s ease-out forwards`;
            
            // Create unique animation for each burst
            const style = document.createElement('style');
            style.textContent = `
                @keyframes burstOut${i} {
                    0% {
                        transform: translate(-50%, -50%) translate(0, 0) scale(1);
                        opacity: 1;
                    }
                    100% {
                        transform: translate(-50%, -50%) 
                            translate(
                                ${Math.cos(angle * Math.PI / 180) * distance}px,
                                ${Math.sin(angle * Math.PI / 180) * distance}px
                            ) scale(0);
                        opacity: 0;
                    }
                }
            `;
            document.head.appendChild(style);
            
            document.body.appendChild(burst);
            setTimeout(() => {
                burst.remove();
                style.remove();
            }, duration * 1000);
        }
        
        // Screen flash
        const flash = document.createElement('div');
        flash.style.position = 'fixed';
        flash.style.top = '0';
        flash.style.left = '0';
        flash.style.width = '100%';
        flash.style.height = '100%';
        flash.style.background = 'rgba(0, 255, 255, 0.3)';
        flash.style.pointerEvents = 'none';
        flash.style.zIndex = '9997';
        flash.style.animation = 'flashFade 0.3s ease-out forwards';
        
        if (!document.getElementById('flashAnimation')) {
            const style = document.createElement('style');
            style.id = 'flashAnimation';
            style.textContent = `
                @keyframes flashFade {
                    0% { opacity: 1; }
                    100% { opacity: 0; }
                }
            `;
            document.head.appendChild(style);
        }
        
        document.body.appendChild(flash);
        setTimeout(() => flash.remove(), 300);
    }

    addButtonAnimations() {
        // Add hover and click animations to all buttons
        document.addEventListener('DOMContentLoaded', () => {
            const buttons = document.querySelectorAll('button, .btn, .mic-button');
            
            buttons.forEach(button => {
                button.addEventListener('mouseenter', (e) => {
                    this.createButtonGlow(e.target);
                });
                
                button.addEventListener('click', (e) => {
                    this.createButtonClickEffect(e);
                });
            });
        });
    }

    createButtonGlow(button) {
        if (button.querySelector('.button-glow')) return;
        
        const glow = document.createElement('div');
        glow.className = 'button-glow';
        glow.style.position = 'absolute';
        glow.style.top = '0';
        glow.style.left = '0';
        glow.style.width = '100%';
        glow.style.height = '100%';
        glow.style.background = 'radial-gradient(circle, rgba(0, 255, 255, 0.3), transparent)';
        glow.style.pointerEvents = 'none';
        glow.style.zIndex = '-1';
        glow.style.filter = 'blur(10px)';
        glow.style.opacity = '0';
        glow.style.transition = 'opacity 0.3s ease';
        
        button.style.position = 'relative';
        button.appendChild(glow);
        
        requestAnimationFrame(() => {
            glow.style.opacity = '1';
        });
        
        button.addEventListener('mouseleave', () => {
            glow.style.opacity = '0';
            setTimeout(() => glow.remove(), 300);
        }, { once: true });
    }

    createButtonClickEffect(e) {
        const button = e.currentTarget;
        const rect = button.getBoundingClientRect();
        
        // Create expanding circle from click point
        const circle = document.createElement('div');
        circle.style.position = 'absolute';
        circle.style.left = `${e.clientX - rect.left}px`;
        circle.style.top = `${e.clientY - rect.top}px`;
        circle.style.width = '0';
        circle.style.height = '0';
        circle.style.borderRadius = '50%';
        circle.style.background = 'rgba(0, 255, 255, 0.5)';
        circle.style.transform = 'translate(-50%, -50%)';
        circle.style.pointerEvents = 'none';
        circle.style.animation = 'buttonClickExpand 0.5s ease-out forwards';
        
        if (!document.getElementById('buttonClickAnimation')) {
            const style = document.createElement('style');
            style.id = 'buttonClickAnimation';
            style.textContent = `
                @keyframes buttonClickExpand {
                    0% {
                        width: 0;
                        height: 0;
                        opacity: 1;
                    }
                    100% {
                        width: 200px;
                        height: 200px;
                        opacity: 0;
                    }
                }
            `;
            document.head.appendChild(style);
        }
        
        button.appendChild(circle);
        setTimeout(() => circle.remove(), 500);
    }

    // Add smooth scroll behavior
    smoothScroll(target, duration = 800) {
        const targetPosition = target.getBoundingClientRect().top;
        const startPosition = window.pageYOffset;
        const distance = targetPosition;
        let startTime = null;
        
        function animation(currentTime) {
            if (startTime === null) startTime = currentTime;
            const timeElapsed = currentTime - startTime;
            const run = ease(timeElapsed, startPosition, distance, duration);
            window.scrollTo(0, run);
            if (timeElapsed < duration) requestAnimationFrame(animation);
        }
        
        function ease(t, b, c, d) {
            t /= d / 2;
            if (t < 1) return c / 2 * t * t + b;
            t--;
            return -c / 2 * (t * (t - 2) - 1) + b;
        }
        
        requestAnimationFrame(animation);
    }
}

// Export for use in main.js
window.ParallaxHandler = ParallaxHandler;
