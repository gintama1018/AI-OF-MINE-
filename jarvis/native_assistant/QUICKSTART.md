# 🚀 JARVIS Native Assistant - Quick Start Guide

## 🎯 What You're Getting

A **native Windows AI assistant** that:
- 👂 **Always listens** for "Hey Jarvis" (like Siri)
- 🎨 **Shows beautiful UI** overlay when activated
- 🧠 **Uses Gemini AI** for intelligent responses
- 🗣️ **Speaks back** to you naturally
- ⚡ **Controls your PC** (Spotify, browser, system, etc.)
- 💻 **Runs in background** 24/7

---

## ⚡ Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis\native_assistant"
pip install -r requirements.txt
```

**Note**: If `pyaudio` fails:
```bash
pip install pipwin
pipwin install pyaudio
```

### Step 2: Set Up API Key

Make sure your `.env` file (in parent folder) has:
```env
GEMINI_API_KEY=your-key-here
```

### Step 3: Run JARVIS

**Option A: Quick Demo** (test UI first)
```bash
python quick_demo.py
```

**Option B: Full System**
```bash
python jarvis_main.py
```

Or just double-click: `start.bat`

---

## 🎤 How to Use

1. **Start JARVIS** (using one of the methods above)
2. **Say "Hey Jarvis"** (or just "Jarvis")
3. **Watch UI appear** with beautiful animation
4. **Speak your command** when it's listening (green waves)
5. **Get response** - JARVIS will speak back!

---

## 💬 Example Commands

### General Conversation
- "Hey Jarvis, what's the weather like?"
- "Hey Jarvis, tell me a joke"
- "Hey Jarvis, what's 25 times 47?"

### Music Control (Spotify)
- "Hey Jarvis, play Bohemian Rhapsody"
- "Hey Jarvis, pause music"
- "Hey Jarvis, next song"
- "Hey Jarvis, set volume to 50"

### Web Browsing
- "Hey Jarvis, search for Python tutorials"
- "Hey Jarvis, open YouTube"
- "Hey Jarvis, search Google for AI news"

### System Control
- "Hey Jarvis, set volume to 70"
- "Hey Jarvis, increase brightness"
- "Hey Jarvis, what time is it?"

---

## 🎨 UI States

| Color | State | Meaning |
|-------|-------|---------|
| 🟢 Green | Listening | Recording your voice |
| 🟣 Purple | Thinking | Processing with AI |
| 🔴 Red | Speaking | JARVIS is responding |
| 🔵 Blue | Idle | Ready for wake word |

---

## 🔧 Troubleshooting

### "Wake word not detected"
- Speak clearly: "Hey Jarvis"
- Check microphone permissions
- Lower threshold in `wake_word_engine.py` (line 40)

### "No module named 'pyaudio'"
```bash
pip install pipwin
pipwin install pyaudio
```

### "Gemini API Error"
- Check your API key in `.env`
- Verify internet connection
- Try: https://aistudio.google.com/apikey

### UI doesn't appear
- Check if Python has display permissions
- Try running as administrator
- Ensure tkinter is installed: `python -m tkinter`

---

## 📦 File Structure

```
native_assistant/
├── jarvis_main.py           # 🚀 Main app - Start here
├── wake_word_engine.py      # 👂 Wake word detection
├── native_ui.py             # 🎨 Siri-like overlay
├── voice_processor.py       # 🎤 Voice ↔ AI pipeline
├── service_integration.py   # 🔌 Spotify, Browser, etc.
├── windows_service.py       # 🪟 Run as Windows service
├── requirements.txt         # 📋 Dependencies
├── start.bat               # ⚡ Quick start script
├── setup.bat               # 🔧 Full setup script
├── test_components.py      # 🧪 Test individual parts
└── quick_demo.py           # 🎬 Quick UI demo
```

---

## 🚀 Advanced Usage

### Run as Background Service

```bash
# Install as Windows service
python windows_service.py install

# Start service
python windows_service.py start

# Stop service
python windows_service.py stop
```

### Auto-Start on Boot

1. Build executable: `build.bat`
2. Create shortcut to `dist\JARVIS.exe`
3. Move to: `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup`

### Build Standalone .exe

```bash
build.bat
```

Creates: `dist\JARVIS.exe` (portable, no Python needed!)

---

## 🎯 Testing

### Test Individual Components
```bash
python test_components.py
```

Tests:
- ✅ Wake word detection
- ✅ UI overlay
- ✅ Voice processing
- ✅ Service integration

### Quick UI Demo
```bash
python quick_demo.py
```

Shows UI animation without full setup.

---

## 🔐 Privacy & Performance

| Feature | Details |
|---------|---------|
| Wake Word | **100% Local** - Runs on your PC |
| Voice Recognition | Uses Google Speech API |
| AI Processing | Gemini API (cloud) |
| CPU Usage | ~1-2% (idle) |
| RAM Usage | ~100-150MB |
| Internet | Only for AI & speech recognition |

---

## 🎓 What's Different from Web Apps?

| Feature | Web App ❌ | Native JARVIS ✅ |
|---------|-----------|------------------|
| Always listening | No | Yes |
| Wake word | No | Yes ("Hey Jarvis") |
| Background service | No | Yes (24/7) |
| System integration | Limited | Full (Spotify, etc.) |
| Startup time | Slow | Instant |
| Resource usage | Heavy | Light |

---

## 🆘 Need Help?

1. **Test components first**: `python test_components.py`
2. **Check logs**: Look for error messages in terminal
3. **Verify setup**: Make sure `.env` has `GEMINI_API_KEY`
4. **Update dependencies**: `pip install -r requirements.txt --upgrade`

---

## 🎉 You're Ready!

```bash
python jarvis_main.py
```

Then say: **"Hey Jarvis"** 

✨ Welcome to the future! ✨

---

**Made with 💙 by the JARVIS team**
