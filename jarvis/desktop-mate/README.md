# ANANYA Desktop Mate

Professional AI Desktop Assistant with Electron

## Features

✨ **All AI Features Integrated:**
- 🤖 Gemini 2.0 Flash AI Chat
- 🎵 Spotify Music Control
- 💬 WhatsApp Messaging
- 📁 File Search & Management
- 💻 Code Execution
- ⚙️ System Control (Shutdown, Restart, Sleep, Lock)
- 📧 Gmail Integration
- 🌐 Browser Automation

🎭 **Desktop Mate Features:**
- Animated character on your desktop
- Draggable and always-on-top
- Click to chat
- Right-click for quick actions
- System tray integration
- Global keyboard shortcuts
- Voice command support (coming soon)

## Installation

### 1. Install Dependencies

**Python Backend:**
```bash
cd desktop-mate
pip install flask flask-cors psutil
```

**Electron Frontend:**
```bash
npm install
```

### 2. Start the Application

**Terminal 1 - Start Python Backend:**
```bash
python backend_server.py
```

**Terminal 2 - Start Desktop Mate:**
```bash
npm start
```

## Usage

### Interactions

- **Left Click**: Open chat window
- **Right Click**: Quick action menu
- **Drag**: Move character anywhere on screen
- **System Tray**: Access from taskbar
- **Keyboard Shortcuts**:
  - `Ctrl+Shift+A`: Show/Hide mate
  - `Ctrl+Shift+V`: Voice activation

### Quick Actions

1. **🎤 Voice Command**: Activate voice control
2. **🎵 Play Music**: Control Spotify
3. **💬 WhatsApp**: Send messages
4. **📁 Search Files**: Find files on PC
5. **💻 Execute Code**: Run Python code
6. **⚙️ System Control**: Shutdown, restart, etc.

### Chat Commands

Talk naturally with your AI assistant:
- "Play Bohemian Rhapsody"
- "Send WhatsApp to John: Meeting at 5pm"
- "Search for my Python files"
- "Execute code: print('Hello')"
- "Lock my PC"

## Architecture

```
desktop-mate/
├── main.js              # Electron main process
├── renderer.js          # Frontend logic
├── index.html           # Character UI
├── styles/
│   └── character.css    # Character styling
├── assets/
│   └── icon.png         # App icon
├── backend_server.py    # Python Flask API
└── package.json         # Node dependencies
```

## API Endpoints

- `GET /api/stats` - System statistics
- `POST /api/ai/chat` - Chat with AI
- `POST /api/voice` - Voice commands
- `POST /api/music` - Spotify control
- `POST /api/whatsapp` - WhatsApp messages
- `POST /api/files` - File operations
- `POST /api/code/execute` - Code execution
- `POST /api/system` - System control
- `POST /api/email` - Email operations
- `POST /api/browser` - Browser automation

## Development

### Character States

- **Idle**: Gentle bouncing animation
- **Talking**: Speaking to user
- **Listening**: Processing voice input
- **Working**: Executing tasks

### Customization

Edit `styles/character.css` to customize:
- Character appearance
- Animations
- Colors
- Size

## Troubleshooting

**Backend not connecting:**
- Ensure Python server is running on port 5000
- Check if all services are initialized

**Electron not starting:**
- Run `npm install` to install dependencies
- Check Node.js version (requires 16+)

**Character not visible:**
- Check if window is transparent
- Ensure GPU acceleration is enabled

## Future Enhancements

- [ ] Real voice recognition
- [ ] Custom character skins
- [ ] Plugin system
- [ ] Multi-monitor support
- [ ] Screen recording integration
- [ ] Smart home control

## Credits

Created with ❤️ by Your Team
Powered by Electron, Flask, and Gemini AI

---

**Enjoy your AI Desktop Mate! 🚀**
