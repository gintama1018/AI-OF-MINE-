// ==========================================
// GLOWING EFFECT - Vanilla JS
// Converted from React to Vanilla JS
// ==========================================

class GlowingEffect {
    constructor(element, options = {}) {
        this.element = element;
        this.options = {
            blur: options.blur || 0,
            inactiveZone: options.inactiveZone || 0.7,
            proximity: options.proximity || 0,
            spread: options.spread || 20,
            glow: options.glow !== undefined ? options.glow : false,
            movementDuration: options.movementDuration || 2,
            borderWidth: options.borderWidth || 1,
            disabled: options.disabled !== undefined ? options.disabled : true,
        };
        
        this.lastPosition = { x: 0, y: 0 };
        this.animationFrame = null;
        this.currentAngle = 0;
        
        this.init();
    }
    
    init() {
        if (this.options.disabled) return;
        
        this.setupStyles();
        this.setupEventListeners();
    }
    
    setupStyles() {
        this.element.style.setProperty('--blur', `${this.options.blur}px`);
        this.element.style.setProperty('--spread', this.options.spread);
        this.element.style.setProperty('--start', '0');
        this.element.style.setProperty('--active', '0');
        this.element.style.setProperty('--glowingeffect-border-width', `${this.options.borderWidth}px`);
    }
    
    setupEventListeners() {
        const handleMove = (e) => {
            if (this.animationFrame) {
                cancelAnimationFrame(this.animationFrame);
            }
            
            this.animationFrame = requestAnimationFrame(() => {
                this.updateGlow(e);
            });
        };
        
        document.body.addEventListener('mousemove', handleMove);
        window.addEventListener('scroll', () => handleMove(this.lastPosition));
    }
    
    updateGlow(e) {
        const rect = this.element.getBoundingClientRect();
        const mouseX = e.x || e.clientX;
        const mouseY = e.y || e.clientY;
        
        this.lastPosition = { x: mouseX, y: mouseY };
        
        const centerX = rect.left + rect.width * 0.5;
        const centerY = rect.top + rect.height * 0.5;
        
        const distanceFromCenter = Math.hypot(
            mouseX - centerX,
            mouseY - centerY
        );
        
        const inactiveRadius = 0.5 * Math.min(rect.width, rect.height) * this.options.inactiveZone;
        
        if (distanceFromCenter < inactiveRadius) {
            this.element.style.setProperty('--active', '0');
            return;
        }
        
        const isActive =
            mouseX > rect.left - this.options.proximity &&
            mouseX < rect.left + rect.width + this.options.proximity &&
            mouseY > rect.top - this.options.proximity &&
            mouseY < rect.top + rect.height + this.options.proximity;
        
        this.element.style.setProperty('--active', isActive ? '1' : '0');
        
        if (!isActive) return;
        
        let targetAngle =
            (180 * Math.atan2(mouseY - centerY, mouseX - centerX)) / Math.PI + 90;
        
        const angleDiff = ((targetAngle - this.currentAngle + 180) % 360) - 180;
        const newAngle = this.currentAngle + angleDiff;
        
        this.animateAngle(this.currentAngle, newAngle);
        this.currentAngle = newAngle;
    }
    
    animateAngle(from, to) {
        const duration = this.options.movementDuration * 1000;
        const startTime = performance.now();
        
        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            // Cubic bezier easing
            const eased = this.cubicBezier(progress, 0.16, 1, 0.3, 1);
            const value = from + (to - from) * eased;
            
            this.element.style.setProperty('--start', String(value));
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            }
        };
        
        requestAnimationFrame(animate);
    }
    
    cubicBezier(t, p1, p2, p3, p4) {
        const c = 3 * p1;
        const b = 3 * (p3 - p1) - c;
        const a = 1 - c - b;
        return ((a * t + b) * t + c) * t;
    }
}

window.GlowingEffect = GlowingEffect;
