# Desktop Mate - Quick Setup

## Quick Start (Easiest Way!)

1. **Install Node Dependencies:**
   ```bash
   cd desktop-mate
   npm install
   ```

2. **Install Python Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Everything:**
   - **Option 1 (Windows)**: Double-click `start.bat`
   - **Option 2 (Manual)**:
     - Terminal 1: `python backend_server.py`
     - Terminal 2: `npm start`

## What You'll See

1. A cute animated AI character on your desktop
2. Character bounces gently (idle state)
3. Click to open chat
4. Right-click for quick actions
5. Drag to move anywhere

## First Steps

1. **Click the character** - Opens chat window
2. **Try saying**: "Hello ANANYA!"
3. **Right-click** - See all quick actions
4. **System Tray** - Find the icon in taskbar

## Keyboard Shortcuts

- `Ctrl+Shift+A` - Show/Hide character
- `Ctrl+Shift+V` - Activate voice (coming soon)

## Features to Try

### Music 🎵
Right-click → Play Music → Enter song name

### WhatsApp 💬
Right-click → WhatsApp → Enter contact & message

### File Search 📁
Right-click → Search Files → Enter filename

### Code Execution 💻
Right-click → Execute Code → Paste Python code

### System Control ⚙️
Right-click → System Control → shutdown/restart/sleep/lock

## Troubleshooting

**Character doesn't appear?**
- Check if both backend and frontend are running
- Look for errors in terminal windows

**Features not working?**
- Make sure Python backend started successfully
- Check if all services initialized (green checkmarks)

**Can't drag character?**
- Try left-clicking and holding
- Make sure you're not clicking too fast

## Next Steps

Once working:
1. Customize character in `styles/character.css`
2. Add more quick actions in `renderer.js`
3. Train AI with your preferences
4. Explore all features!

---

Need help? Check `README.md` for full documentation!
