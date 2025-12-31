# ANANYA UI - Arc Reactor Interface

A futuristic, Iron Man-inspired UI for the ANANYA AI Assistant system.

## 🎯 Features

- **Arc Reactor Interface**: Interactive animated reactor that serves as the main control
- **Control Center**: Full-screen command center with system monitoring
- **Voice Commands**: Speak or type commands naturally
- **Modal System**: Clean popup interfaces for different features
- **Real-time Stats**: CPU, Memory, Network monitoring
- **Custom Cursor**: Cyberpunk-style interactive cursor
- **Scanline Effects**: Retro-futuristic visual effects

## 📁 Project Structure

```
ui/
├── index.html              # Main HTML file
├── styles/
│   ├── main.css           # Base styles
│   ├── reactor.css        # Arc Reactor animations
│   ├── control-center.css # Control Center layout
│   └── modal.css          # Modal & form styles
├── js/
│   ├── cursor.js          # Custom cursor handler
│   ├── reactor.js         # Arc Reactor interactions
│   ├── control-center.js  # Control Center logic
│   ├── modal.js           # Modal system
│   ├── commands.js        # Command processing
│   ├── api.js             # Backend API calls
│   └── main.js            # Main initializer
└── README.md
```

## 🚀 Quick Start

### 1. Start Backend Server

```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis"
python backend_server.py
```

Backend should be running on: `http://127.0.0.1:5000`

### 2. Open UI

Simply open `index.html` in your browser:

```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis\ui"
start index.html
```

Or use a local server (recommended):

```bash
# Using Python
python -m http.server 8080

# Then open: http://localhost:8080
```

## 🎮 How to Use

### Main Screen
- **Click Arc Reactor**: Enter Control Center
- **Type Command**: Use the command input box
- **Click Mic**: Activate voice input (when backend supports it)

### Control Center
- **Left Panel**: System statistics and monitoring
- **Center**: Animated Arc Reactor
- **Right Panel**: Quick action commands
- **Top Bar**: Real-time CPU, Memory, Time
- **Close Button**: Return to main screen

### Quick Commands
- **♪ Media Control**: Play music, control Spotify
- **✉ Messaging**: Send WhatsApp, Email, SMS
- **📁 File Manager**: Organize, clean, backup files
- **💻 Code Assistant**: Generate, debug code
- **🎨 AI Image Gen**: Create images with AI
- **⚙ System Control**: Manage display, sound, power
- **⚡ Automation**: Run workflows and routines
- **📊 Analytics**: View usage statistics

## ⌨️ Keyboard Shortcuts

- `Ctrl+K`: Focus command input
- `Ctrl+Space`: Toggle voice input
- `Ctrl+Enter`: Open Control Center
- `Escape`: Close modals/Control Center

## 🔧 API Integration

The UI connects to backend at `http://127.0.0.1:5000`

### Available Endpoints

```javascript
// System
GET  /api/stats              - System statistics
POST /api/command            - Generic command

// Music
POST /api/music              - Music control

// Messaging
POST /api/whatsapp           - Send WhatsApp
POST /api/email/send         - Send email

// Files
POST /api/files              - File operations

// Code
POST /api/code/execute       - Code generation

// System Control
POST /api/system             - System control
POST /api/system/volume      - Volume control
POST /api/system/screenshot  - Take screenshot

// Apps
POST /api/app/launch         - Launch application
POST /api/app/close          - Close application
GET  /api/app/list           - List running apps

// AI
POST /api/ai/chat            - AI conversation

// Automation
POST /api/automation/run     - Run automation
POST /api/automation/create  - Create automation
```

## 🎨 Customization

### Colors
The main theme color is cyan (`#0ff`). To change:

1. Edit `styles/main.css`
2. Replace `#0ff` and `rgba(0, 255, 255, ...)` with your color

### Animations
- Reactor pulse: `styles/reactor.css` - `@keyframes corePulse`
- Ring rotation: `styles/reactor.css` - `@keyframes rotateRing`
- Scanline: `styles/main.css` - `@keyframes scan`

### Add New Commands
1. Add modal template in `js/modal.js`
2. Add command handler in `js/commands.js`
3. Add API call in `js/api.js`

## 🐛 Debugging

Open browser console (F12) and use debug tools:

```javascript
// Test backend connection
ANANYA.debug.testConnection()

// Open Control Center programmatically
ANANYA.debug.openControlCenter()

// Test modals
ANANYA.debug.openModal('music')
ANANYA.debug.closeModal()

// Access handlers
ANANYA.handlers.command()
ANANYA.handlers.reactor()
```

## 📝 Notes

- UI is fully client-side (HTML/CSS/JavaScript)
- No build process required
- Works offline (except API calls)
- Responsive design for different screen sizes
- Custom cursor disabled on touch devices

## 🔮 Future Enhancements

- [ ] Real voice recognition integration
- [ ] WebSocket for real-time updates
- [ ] Settings panel for customization
- [ ] Theme switcher (colors, effects)
- [ ] Mobile-responsive layout
- [ ] PWA support (offline mode)
- [ ] Notification system improvements
- [ ] Command history
- [ ] Drag-and-drop file upload

## 🤝 Contributing

This is part of the ANANYA project. Feel free to:
1. Modify styles and animations
2. Add new features
3. Improve API integration
4. Enhance user experience

## 📜 License

Part of ANANYA AI Assistant System
