# 🤖 JARVIS Native Assistant

**Native OS-level AI assistant with wake-word detection** - Just like Siri, but for your PC!

## 🌟 Features

- 🎤 **Always-On Wake Word Detection** - Say "Hey Jarvis" anytime
- 🎨 **Beautiful Native UI** - Siri-like wave animation overlay
- 🧠 **Powered by Gemini AI** - Advanced conversation and intelligence
- 🗣️ **Natural Voice Interaction** - Speak naturally, get spoken responses
- ⚡ **Lightweight & Fast** - Runs in background, minimal resource usage
- 🔒 **Privacy-First** - Wake word detection runs locally on your machine

## 🚀 Quick Start

### Option 1: Run Directly (Development)

1. **Install Dependencies**
   ```bash
   cd native_assistant
   pip install -r requirements.txt
   ```

2. **Configure API Key**
   - Make sure your `.env` file in the parent directory has `GEMINI_API_KEY`

3. **Run JARVIS**
   ```bash
   python jarvis_main.py
   ```
   
   Or double-click `start.bat`

4. **Say "Hey Jarvis"** to activate!

### Option 2: Build Executable (Production)

1. **Build**
   ```bash
   cd native_assistant
   build.bat
   ```

2. **Run**
   - Double-click `dist/JARVIS.exe`
   - Add to Windows Startup folder for auto-start

## 🎯 How It Works

```
1. 👂 Wake Word Detection (Always Listening)
   ↓
2. 🌟 Wake Word Detected → Show UI
   ↓
3. 🎤 Listen for Your Command
   ↓
4. 🧠 Process with Gemini AI
   ↓
5. 🗣️ Speak Response
   ↓
6. 💤 Return to Listening
```

## 📁 Architecture

```
native_assistant/
├── jarvis_main.py          # Main application
├── wake_word_engine.py     # Wake word detection
├── native_ui.py            # Siri-like UI overlay
├── voice_processor.py      # Voice → AI → Speech
├── windows_service.py      # Windows service wrapper
├── requirements.txt        # Dependencies
├── start.bat              # Quick start script
└── build.bat              # Build executable
```

## 🎨 UI States

- 🟢 **Listening** - Green waves (capturing your voice)
- 🟣 **Thinking** - Purple waves (processing with AI)
- 🔴 **Speaking** - Red waves (speaking response)
- 🔵 **Idle** - Blue waves (ready for wake word)

## 🔧 Configuration

Edit `jarvis_main.py` to customize:

```python
# Wake word (can be "jarvis", "hey_jarvis", "alexa", etc.)
wake_word="hey_jarvis"

# Detection threshold (0-1, higher = more strict)
threshold=0.5

# UI colors and animation speed
```

## 📋 Requirements

- **Python** 3.10+
- **Windows** 10/11
- **Microphone** (any USB or built-in mic)
- **Internet** (for Gemini AI only, wake word is offline)

## 🎤 Available Wake Words

OpenWakeWord supports several pre-trained models:

- `hey_jarvis` ✅ (Default)
- `jarvis`
- `alexa`
- `hey_mycroft`
- `hey_rhasspy`

## 🚀 Advanced Usage

### Run as Windows Service

```bash
# Install service
python windows_service.py install

# Start service
python windows_service.py start

# Stop service
python windows_service.py stop
```

### Auto-Start on Login

1. Build executable: `build.bat`
2. Create shortcut to `dist/JARVIS.exe`
3. Move shortcut to: `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup`

## 🛠️ Troubleshooting

### "No module named 'pyaudio'"
```bash
# Windows
pip install pipwin
pipwin install pyaudio
```

### "Wake word not detected"
- Check microphone permissions
- Lower threshold in `wake_word_engine.py`
- Speak clearly: "Hey Jarvis"

### "Gemini API Error"
- Verify `GEMINI_API_KEY` in `.env`
- Check internet connection

## 📊 Performance

- **CPU Usage**: ~1-2% (idle listening)
- **RAM Usage**: ~100-150MB
- **Wake Word Latency**: <500ms
- **Response Time**: 2-4 seconds (depends on Gemini)

## 🎯 Next Steps

- [ ] Integrate with existing JARVIS services (Spotify, Email, etc.)
- [ ] Add custom wake word training
- [ ] Multi-language support
- [ ] Offline AI mode (local LLM)
- [ ] Mobile app companion

## 📝 License

Same as parent JARVIS project

---

**Made with 💙 by the JARVIS team**

*Say "Hey Jarvis" and experience the future of AI assistants!*
