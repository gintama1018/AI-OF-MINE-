// ==========================================
// VAPORIZE TEXT EFFECT - Vanilla JS
// ==========================================

class VaporizeText {
    constructor(canvasId, options = {}) {
        this.canvas = document.getElementById(canvasId);
        if (!this.canvas) {
            console.error(`Canvas with id ${canvasId} not found`);
            return;
        }
        
        this.ctx = this.canvas.getContext('2d');
        this.options = {
            texts: options.texts || ['WELCOME', 'SIR'],
            fontSize: options.fontSize || 80,
            fontFamily: options.fontFamily || 'Space Grotesk, sans-serif',
            fontWeight: options.fontWeight || 700,
            color: options.color || 'rgb(0, 217, 255)',
            spread: options.spread || 5,
            density: options.density || 5,
            vaporizeDuration: options.vaporizeDuration || 2000,
            fadeInDuration: options.fadeInDuration || 1000,
            waitDuration: options.waitDuration || 500,
            direction: options.direction || 'left-to-right',
            alignment: options.alignment || 'center',
        };
        
        this.particles = [];
        this.currentTextIndex = 0;
        this.animationState = 'static'; // static, vaporizing, fadingIn, waiting
        this.vaporizeProgress = 0;
        this.fadeOpacity = 0;
        this.lastTime = performance.now();
        this.dpr = window.devicePixelRatio || 1;
        this.animationFrameId = null;
        this.textBoundaries = null;
        
        this.init();
    }
    
    init() {
        this.setupCanvas();
        this.renderText();
        
        // Start animation after 500ms
        setTimeout(() => {
            this.animationState = 'vaporizing';
            this.animate();
        }, 500);
        
        // Handle resize
        window.addEventListener('resize', () => this.handleResize());
    }
    
    setupCanvas() {
        const rect = this.canvas.getBoundingClientRect();
        this.canvas.width = rect.width * this.dpr;
        this.canvas.height = rect.height * this.dpr;
        this.canvas.style.width = rect.width + 'px';
        this.canvas.style.height = rect.height + 'px';
        this.ctx.scale(this.dpr, this.dpr);
    }
    
    handleResize() {
        this.setupCanvas();
        this.renderText();
    }
    
    renderText() {
        const currentText = this.options.texts[this.currentTextIndex];
        const rect = this.canvas.getBoundingClientRect();
        
        // Clear canvas
        this.ctx.clearRect(0, 0, rect.width, rect.height);
        
        // Set font
        this.ctx.font = `${this.options.fontWeight} ${this.options.fontSize}px ${this.options.fontFamily}`;
        this.ctx.fillStyle = this.options.color;
        this.ctx.textAlign = this.options.alignment;
        this.ctx.textBaseline = 'middle';
        
        // Calculate position
        let textX;
        if (this.options.alignment === 'center') {
            textX = rect.width / 2;
        } else if (this.options.alignment === 'left') {
            textX = 0;
        } else {
            textX = rect.width;
        }
        const textY = rect.height / 2;
        
        // Get text boundaries
        const metrics = this.ctx.measureText(currentText);
        const textWidth = metrics.width;
        let textLeft;
        
        if (this.options.alignment === 'center') {
            textLeft = textX - textWidth / 2;
        } else if (this.options.alignment === 'left') {
            textLeft = textX;
        } else {
            textLeft = textX - textWidth;
        }
        
        this.textBoundaries = {
            left: textLeft,
            right: textLeft + textWidth,
            width: textWidth,
        };
        
        // Draw text
        this.ctx.fillText(currentText, textX, textY);
        
        // Create particles from text
        this.createParticles();
    }
    
    createParticles() {
        this.particles = [];
        const rect = this.canvas.getBoundingClientRect();
        const imageData = this.ctx.getImageData(0, 0, rect.width * this.dpr, rect.height * this.dpr);
        const data = imageData.data;
        
        const sampleRate = Math.max(1, Math.floor(3 / this.options.density));
        
        for (let y = 0; y < imageData.height; y += sampleRate) {
            for (let x = 0; x < imageData.width; x += sampleRate) {
                const index = (y * imageData.width + x) * 4;
                const alpha = data[index + 3];
                
                if (alpha > 0) {
                    const originalAlpha = alpha / 255;
                    this.particles.push({
                        x: x / this.dpr,
                        y: y / this.dpr,
                        originalX: x / this.dpr,
                        originalY: y / this.dpr,
                        r: data[index],
                        g: data[index + 1],
                        b: data[index + 2],
                        opacity: originalAlpha,
                        originalAlpha: originalAlpha,
                        velocityX: 0,
                        velocityY: 0,
                        angle: 0,
                        speed: 0,
                        shouldFadeQuickly: false,
                    });
                }
            }
        }
        
        // Clear canvas after sampling
        const rectClear = this.canvas.getBoundingClientRect();
        this.ctx.clearRect(0, 0, rectClear.width, rectClear.height);
    }
    
    animate(currentTime = performance.now()) {
        const deltaTime = (currentTime - this.lastTime) / 1000;
        this.lastTime = currentTime;
        
        const rect = this.canvas.getBoundingClientRect();
        this.ctx.clearRect(0, 0, rect.width, rect.height);
        
        switch (this.animationState) {
            case 'static':
                this.renderParticles();
                break;
                
            case 'vaporizing':
                this.vaporizeProgress += deltaTime * 100 / (this.options.vaporizeDuration / 1000);
                
                if (this.textBoundaries) {
                    const progress = Math.min(100, this.vaporizeProgress);
                    const vaporizeX = this.options.direction === 'left-to-right'
                        ? this.textBoundaries.left + this.textBoundaries.width * progress / 100
                        : this.textBoundaries.right - this.textBoundaries.width * progress / 100;
                    
                    const allVaporized = this.updateParticles(vaporizeX, deltaTime);
                    this.renderParticles();
                    
                    if (this.vaporizeProgress >= 100 && allVaporized) {
                        this.currentTextIndex = (this.currentTextIndex + 1) % this.options.texts.length;
                        this.animationState = 'fadingIn';
                        this.fadeOpacity = 0;
                        this.renderText(); // Prepare next text
                    }
                }
                break;
                
            case 'fadingIn':
                this.fadeOpacity += deltaTime * 1000 / this.options.fadeInDuration;
                
                this.particles.forEach(particle => {
                    particle.x = particle.originalX;
                    particle.y = particle.originalY;
                    const opacity = Math.min(this.fadeOpacity, 1) * particle.originalAlpha;
                    this.ctx.fillStyle = `rgba(${particle.r}, ${particle.g}, ${particle.b}, ${opacity})`;
                    this.ctx.fillRect(particle.x, particle.y, 1, 1);
                });
                
                if (this.fadeOpacity >= 1) {
                    this.animationState = 'waiting';
                    setTimeout(() => {
                        this.animationState = 'vaporizing';
                        this.vaporizeProgress = 0;
                        this.resetParticles();
                    }, this.options.waitDuration);
                }
                break;
                
            case 'waiting':
                this.renderParticles();
                break;
        }
        
        this.animationFrameId = requestAnimationFrame((time) => this.animate(time));
    }
    
    updateParticles(vaporizeX, deltaTime) {
        let allVaporized = true;
        const SPREAD = this.options.spread;
        
        this.particles.forEach(particle => {
            const shouldVaporize = this.options.direction === 'left-to-right'
                ? particle.originalX <= vaporizeX
                : particle.originalX >= vaporizeX;
            
            if (shouldVaporize) {
                if (particle.speed === 0) {
                    particle.angle = Math.random() * Math.PI * 2;
                    particle.speed = (Math.random() * 1 + 0.5) * SPREAD;
                    particle.velocityX = Math.cos(particle.angle) * particle.speed;
                    particle.velocityY = Math.sin(particle.angle) * particle.speed;
                    particle.shouldFadeQuickly = Math.random() > 0.7;
                }
                
                if (particle.shouldFadeQuickly) {
                    particle.opacity = Math.max(0, particle.opacity - deltaTime * 2);
                } else {
                    const dx = particle.originalX - particle.x;
                    const dy = particle.originalY - particle.y;
                    const distanceFromOrigin = Math.sqrt(dx * dx + dy * dy);
                    const dampingFactor = Math.max(0.95, 1 - distanceFromOrigin / (100 * SPREAD));
                    
                    particle.velocityX = (particle.velocityX + dx * 0.002) * dampingFactor;
                    particle.velocityY = (particle.velocityY + dy * 0.002) * dampingFactor;
                    
                    particle.x += particle.velocityX * deltaTime * 20;
                    particle.y += particle.velocityY * deltaTime * 10;
                    particle.opacity = Math.max(0, particle.opacity - deltaTime * 0.25);
                }
                
                if (particle.opacity > 0.01) allVaporized = false;
            } else {
                allVaporized = false;
            }
        });
        
        return allVaporized;
    }
    
    renderParticles() {
        this.particles.forEach(particle => {
            if (particle.opacity > 0) {
                this.ctx.fillStyle = `rgba(${particle.r}, ${particle.g}, ${particle.b}, ${particle.opacity})`;
                this.ctx.fillRect(particle.x, particle.y, 1, 1);
            }
        });
    }
    
    resetParticles() {
        this.particles.forEach(particle => {
            particle.x = particle.originalX;
            particle.y = particle.originalY;
            particle.opacity = particle.originalAlpha;
            particle.speed = 0;
            particle.velocityX = 0;
            particle.velocityY = 0;
        });
    }
    
    destroy() {
        if (this.animationFrameId) {
            cancelAnimationFrame(this.animationFrameId);
        }
        window.removeEventListener('resize', this.handleResize);
    }
}

// Make available globally
window.VaporizeText = VaporizeText;
