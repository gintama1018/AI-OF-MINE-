// ==========================================
// ANANYA UI - API Handler
// ==========================================

class API {
    static BASE_URL = 'http://127.0.0.1:5000';

    // Generic API call method
    static async call(endpoint, method = 'GET', data = null) {
        try {
            const options = {
                method: method,
                headers: {
                    'Content-Type': 'application/json',
                }
            };

            if (data && method !== 'GET') {
                options.body = JSON.stringify(data);
            }

            const response = await fetch(`${this.BASE_URL}${endpoint}`, options);
            
            if (!response.ok) {
                throw new Error(`API Error: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('API Call Failed:', error);
            throw error;
        }
    }

    // System Stats
    static async getSystemStats() {
        return await this.call('/api/stats');
    }

    // Voice Command
    static async startVoice() {
        return await this.call('/api/voice/start', 'POST');
    }

    static async stopVoice() {
        return await this.call('/api/voice/stop', 'POST');
    }

    // Generic Command
    static async sendCommand(command) {
        return await this.call('/api/command', 'POST', { command });
    }

    // Music Control
    static async playMusic(query) {
        return await this.call('/api/music', 'POST', { 
            action: 'play',
            query: query
        });
    }

    static async pauseMusic() {
        return await this.call('/api/music', 'POST', { action: 'pause' });
    }

    static async stopMusic() {
        return await this.call('/api/music', 'POST', { action: 'stop' });
    }

    // Messaging
    static async sendMessage(platform, recipient, message) {
        const endpoints = {
            'whatsapp': '/api/whatsapp',
            'email': '/api/email/send',
            'sms': '/api/sms'
        };

        const endpoint = endpoints[platform] || '/api/whatsapp';
        
        return await this.call(endpoint, 'POST', {
            recipient: recipient,
            message: message
        });
    }

    // File Operations
    static async fileOperation(operation) {
        return await this.call('/api/files', 'POST', {
            operation: operation
        });
    }

    // Code Generation
    static async generateCode(prompt, mode, language) {
        return await this.call('/api/code/execute', 'POST', {
            mode: mode,
            language: language,
            prompt: prompt
        });
    }

    // Image Generation
    static async generateImage(prompt, style) {
        return await this.call('/api/image/generate', 'POST', {
            prompt: prompt,
            style: style
        });
    }

    // System Control
    static async systemControl(type) {
        return await this.call('/api/system', 'POST', {
            control: type
        });
    }

    static async setVolume(level) {
        return await this.call('/api/system/volume', 'POST', {
            action: 'set',
            level: level
        });
    }

    static async takeScreenshot() {
        return await this.call('/api/system/screenshot', 'POST');
    }

    // Automation
    static async runAutomation(type) {
        return await this.call('/api/automation/run', 'POST', {
            type: type
        });
    }

    static async createAutomation(name, steps) {
        return await this.call('/api/automation/create', 'POST', {
            name: name,
            steps: steps
        });
    }

    // App Control
    static async launchApp(appName) {
        return await this.call('/api/app/launch', 'POST', {
            app: appName
        });
    }

    static async closeApp(appName) {
        return await this.call('/api/app/close', 'POST', {
            app: appName
        });
    }

    static async listApps() {
        return await this.call('/api/app/list');
    }

    // AI Chat
    static async chat(message) {
        return await this.call('/api/ai/chat', 'POST', {
            message: message
        });
    }

    // Browser Automation
    static async openURL(url) {
        return await this.call('/api/browser/open', 'POST', { url });
    }

    static async youtubeSearch(query) {
        return await this.call('/api/browser/youtube', 'POST', { query });
    }

    static async googleSearch(query) {
        return await this.call('/api/browser/google', 'POST', { query });
    }

    // Power Management
    static async shutdown(delay = 0) {
        return await this.call('/api/system/power', 'POST', {
            action: 'shutdown',
            delay: delay
        });
    }

    static async restart(delay = 0) {
        return await this.call('/api/system/power', 'POST', {
            action: 'restart',
            delay: delay
        });
    }

    static async lockPC() {
        return await this.call('/api/system/power', 'POST', {
            action: 'lock'
        });
    }

    // Screen Recording
    static async startRecording() {
        return await this.call('/api/screen/record', 'POST', { action: 'start' });
    }

    static async stopRecording() {
        return await this.call('/api/screen/record', 'POST', { action: 'stop' });
    }

    // Notifications
    static async sendNotification(title, message, urgency = 'normal') {
        return await this.call('/api/notification', 'POST', {
            title,
            message,
            urgency
        });
    }

    // Analytics
    static async getAnalytics() {
        return await this.call('/api/analytics');
    }
}

// Test connection on load
document.addEventListener('DOMContentLoaded', async () => {
    try {
        const stats = await API.getSystemStats();
        console.log('✅ Backend connected successfully');
        console.log('System stats:', stats);
    } catch (error) {
        console.error('❌ Backend connection failed');
        console.error('Make sure backend server is running on http://127.0.0.1:5000');
        
        // Show connection error notification
        const notification = document.createElement('div');
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: rgba(255, 0, 0, 0.2);
            border: 2px solid #f00;
            color: #f00;
            padding: 15px 30px;
            font-family: 'Courier New', monospace;
            letter-spacing: 2px;
            z-index: 9999;
            box-shadow: 0 0 30px rgba(255, 0, 0, 0.6);
        `;
        notification.innerHTML = `
            ⚠ BACKEND OFFLINE<br>
            <small style="font-size: 10px; opacity: 0.7;">Start server: python backend_server.py</small>
        `;
        document.body.appendChild(notification);
    }
});
