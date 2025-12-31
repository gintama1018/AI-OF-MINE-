# 🚀 ANANYA UI - Quick Setup Guide

## Option 1: Quick Start (Recommended)

Double-click: **`start-full.bat`**

This will:
1. ✅ Start backend server (port 5000)
2. ✅ Start UI server (port 8080)
3. ✅ Open browser automatically

---

## Option 2: Manual Start

### Step 1: Start Backend
```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis"
python backend_server.py
```

### Step 2: Start UI Server
```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis\ui"
python server.py
```

### Step 3: Open Browser
Open: `http://localhost:8080`

---

## Option 3: Direct File (No Server)

Just open `index.html` in your browser:
```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis\ui"
start index.html
```

⚠️ **Note**: Make sure backend is running first!

---

## 🎯 What You'll See

### 1. Main Screen
- Animated Arc Reactor in the center
- Command input at the bottom
- Mic button for voice commands
- Status text at the top

### 2. Control Center (Click Arc Reactor)
- **Welcome animation**: "WELCOME SIR"
- **Full screen interface**:
  - Left: System stats (CPU, Memory, Network)
  - Center: Animated reactor
  - Right: Quick action commands

### 3. Quick Commands
- 🎵 Media Control
- ✉️ Messaging
- 📁 File Manager
- 💻 Code Assistant
- 🎨 AI Image Generator
- ⚙️ System Control
- ⚡ Automation
- 📊 Analytics

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + K` | Focus command input |
| `Ctrl + Space` | Toggle voice input |
| `Ctrl + Enter` | Open Control Center |
| `Escape` | Close modals/Control Center |

---

## 🐛 Troubleshooting

### Backend Connection Failed
```
❌ BACKEND OFFLINE
```

**Solution**:
1. Check if backend is running: `http://127.0.0.1:5000/api/stats`
2. Start backend: `python backend_server.py`
3. Refresh browser

### CORS Issues
If you see CORS errors in console:

**Solution**:
- Use the provided `server.py` instead of opening HTML directly
- Or install a CORS browser extension

### Port Already in Use
```
OSError: [WinError 10048] Only one usage of each socket address
```

**Solution**:
1. Close other instances
2. Or change port in `server.py`: `PORT = 8081`

---

## 🎨 UI Components

### Files Overview
```
ui/
├── index.html              # Main page
├── styles/
│   ├── main.css           # Global styles, cursor, animations
│   ├── reactor.css        # Arc Reactor effects
│   ├── control-center.css # Control Center layout
│   └── modal.css          # Modal windows
├── js/
│   ├── cursor.js          # Custom cursor tracking
│   ├── reactor.js         # Reactor interactions
│   ├── control-center.js  # Stats & commands
│   ├── modal.js           # Modal system
│   ├── commands.js        # Command processing
│   ├── api.js             # Backend API calls
│   └── main.js            # Initialize everything
├── server.py              # Development server
├── start.bat              # Quick UI start
└── start-full.bat         # Start everything
```

---

## 🔧 Configuration

### Change Backend URL
Edit `js/api.js`:
```javascript
static BASE_URL = 'http://127.0.0.1:5000';
```

### Change UI Port
Edit `server.py`:
```python
PORT = 8080
```

### Customize Colors
Edit `styles/main.css`:
```css
/* Change from cyan (#0ff) to your color */
color: #0ff;  /* Text color */
border: 2px solid #0ff;  /* Border color */
box-shadow: 0 0 20px #0ff;  /* Glow effect */
```

---

## 📱 Browser Compatibility

✅ **Tested and Working**:
- Chrome/Edge (Recommended)
- Firefox
- Opera
- Brave

⚠️ **Limited Support**:
- Safari (some CSS animations may differ)
- IE 11 (not recommended)

---

## 💡 Tips

1. **First Time**: Click the Arc Reactor to explore Control Center
2. **Commands**: Type naturally like "play music" or "send message"
3. **Voice**: Click mic button (backend voice support required)
4. **Stats**: Real-time CPU, Memory updates every 5 seconds
5. **Debug**: Open browser console (F12) for debug info

---

## 🎮 Try These Commands

In command input, type:
- `play lofi music`
- `send whatsapp message`
- `organize my files`
- `generate python code`
- `create an image`
- `show system stats`

---

## 📞 Need Help?

Check console (F12) for errors:
```javascript
// Test connection
ANANYA.debug.testConnection()

// Open features
ANANYA.debug.openModal('music')
ANANYA.debug.openControlCenter()
```

---

## 🎉 You're All Set!

Run: **`start-full.bat`** and enjoy ANANYA! 🚀
