# 🎤 JARVIS Voice Commands - Quick Reference

## 🚀 Getting Started

### Launch Interactive Mode
```bash
cd "c:\Users\hp\ONE LAST TIME\jarvis\services\automation"
python voice_controller.py
```

### Import in Your Code
```python
from voice_controller import VoiceController

# Initialize (with LLM for better understanding)
jarvis = VoiceController(use_llm=True)

# Process text command
jarvis.process_text_command("play lofi music")

# Process voice command (when audio input added)
jarvis.process_voice_command(audio_data)
```

---

## 📋 Command Categories

### 1. System Information 🖥️

| Command | What It Does |
|---------|-------------|
| "What's my CPU usage?" | Shows CPU percentage |
| "Show memory info" | Displays RAM usage |
| "Check battery status" | Battery percentage |
| "Disk space" | Available disk space |
| "System info" | Complete system summary |
| "Network stats" | Upload/download speeds |

**Example Output:**
```
CPU usage is 19.8%, RAM usage is 58.2%, Disk usage is 61.5%, Battery is at 84%
```

---

### 2. Application Control 🚀

| Command | What It Does |
|---------|-------------|
| "Open notepad" | Launches Notepad |
| "Open chrome" | Launches Chrome browser |
| "Open calculator" | Launches Calculator |
| "Open Visual Studio Code" | Launches VS Code |
| "Close notepad" | Closes Notepad |
| "Close chrome" | Closes Chrome |

**Supported Apps:**
- notepad, calculator, chrome, firefox, edge
- vscode, word, excel, powerpoint
- Any app name or executable

**Example:**
```
Command: "Open notepad"
Result: Opened notepad ✅
```

---

### 3. YouTube Music 🎵 (WORKING!)

| Command | What It Does |
|---------|-------------|
| "Play lofi hip hop" | Searches & plays on YouTube |
| "Play relaxing piano music" | Searches & plays music |
| "Play songs by Coldplay" | Artist search & play |
| "Play workout music" | Genre/mood search |

**How It Works:**
1. Opens YouTube in browser
2. Searches for your query
3. Clicks first result
4. Starts playing automatically
5. Browser stays open (you can manually close)

**Example:**
```
Command: "Play lofi hip hop"
Result: Playing lofi hip hop on YouTube ✅
Browser: Chrome opens → Searches → Plays "1 A.M Study Session 📚"
```

---

### 4. WhatsApp Messages 💬

| Command | What It Does |
|---------|-------------|
| "Message John" | Opens WhatsApp chat with John |
| "Message Sarah hello there" | Sends "hello there" to Sarah |
| "Tell Mike I'm running late" | Sends message to Mike |

**Setup Required:**
1. First time: Scan QR code with phone
2. Browser remembers session
3. Future commands work automatically

**Example:**
```
Command: "Message John I'll be there soon"
Result: WhatsApp Web opens → Finds John → Sends message
```

---

### 5. Gmail Automation 📧

| Command | What It Does |
|---------|-------------|
| "Send email to john@example.com" | Opens Gmail compose |
| "Email Sarah about meeting" | Opens compose with recipient |

**Setup Required:**
1. Login to Gmail (first time)
2. Browser remembers session
3. You type email content manually

**Example:**
```
Command: "Send email to team@company.com"
Result: Gmail opens → Compose window ready → Type your email
```

---

### 6. File Management 📁

| Command | What It Does |
|---------|-------------|
| "Organize my downloads" | Sorts files by type into folders |
| "Find Python files" | Searches for .py files |
| "Clean downloads folder" | Organizes Downloads |
| "Search for documents" | Finds .doc/.pdf files |

**File Organization:**
- Images → Images folder (.jpg, .png, .gif)
- Documents → Documents folder (.pdf, .docx, .txt)
- Videos → Videos folder (.mp4, .avi, .mkv)
- Archives → Archives folder (.zip, .rar, .7z)
- Code → Code folder (.py, .js, .html, .css)

**Example:**
```
Command: "Organize my downloads"
Result: Organized 27 files in Downloads folder ✅
- 5 images → Images/
- 8 documents → Documents/
- 3 videos → Videos/
- 11 code files → Code/
```

---

### 7. Workflows 🔄

| Command | What It Does |
|---------|-------------|
| "Run morning routine" | Multi-step morning workflow |
| "Start meeting prep" | Meeting preparation workflow |
| "File management workflow" | Organize all file locations |

**Morning Routine Workflow:**
1. Check system status
2. Organize downloads folder
3. Open Chrome
4. Play morning music

**Meeting Prep Workflow:**
1. Close distracting apps
2. Open calendar
3. Check system resources
4. Launch meeting apps

**Example:**
```
Command: "Run morning routine"
Result: 
✅ Step 1: System check complete
✅ Step 2: 15 files organized
✅ Step 3: Chrome opened
✅ Step 4: Playing morning playlist
```

---

## 🎯 Advanced Commands (LLM-Powered)

When `use_llm=True`, JARVIS understands natural language:

| Natural Command | JARVIS Interprets As |
|----------------|---------------------|
| "I need to relax" | Play relaxing music |
| "Tell John I'll be late" | Send WhatsApp message |
| "How's my computer doing?" | System information |
| "Start working" | Run workflow |
| "I'm tired" | Play calming music |
| "Help me focus" | Close distracting apps |

**Example:**
```
Command: "I need to focus on work"
JARVIS: Closes social apps → Plays focus music → Shows system stats
```

---

## 🔧 Testing Commands

### Test System (Without Actions)
```bash
python test_automation.py
# Tests: Apps, System, Files, Commands, Workflows
# Result: 6/6 tests passed ✅
```

### Test Voice Pipeline (Full Integration)
```bash
python test_voice_pipeline.py
# Tests: Text, Browser, LLM, Voice, Errors, Pipeline
# Result: 25/25 tests passed ✅
```

---

## 🎤 Voice Input (Coming Soon)

When audio input is added, you'll be able to:

```
You: "Hey Jarvis" (wake word)
JARVIS: *listening tone*

You: "Play some relaxing music"
JARVIS: "Playing relaxing music on YouTube" *opens YouTube*

You: "What's my battery level?"
JARVIS: "Your battery is at 84 percent"

You: "Organize my downloads"
JARVIS: "Organized 27 files in your Downloads folder"
```

---

## 💡 Pro Tips

### 1. Be Specific
❌ "Play music" → Generic search
✅ "Play lofi hip hop" → Exact results

### 2. Use Natural Language
✅ "Tell John I'm late" (LLM understands)
✅ "How's my CPU?" (Natural query)

### 3. Combine Commands
✅ "Organize files and show system info"
✅ "Open Chrome and play music"

### 4. Error Recovery
If command fails:
- Check app name spelling
- Verify ChromeDriver installed
- Check internet for browser automation
- Review error message for guidance

### 5. Browser Automation
- First run: May need to login (WhatsApp, Gmail)
- Subsequent runs: Sessions remembered
- Headless mode: Runs in background
- Visible mode: See what's happening

---

## 🐛 Troubleshooting

### "Browser not available"
```bash
python install_chromedriver.py
# Installs ChromeDriver automatically
```

### "App not found"
- Use exact app name: "notepad" not "notepad.exe"
- Check app is installed
- Try full path: "C:\\Program Files\\App\\app.exe"

### "Command not recognized"
- Enable LLM: `VoiceController(use_llm=True)`
- Check regex patterns in command_interpreter.py
- Review logs for intent detection

### Voice engines not loading
```bash
# Check Phase 1 engines exist
cd services/intelligence/stt/
cd services/intelligence/tts/

# Install dependencies
pip install whisper edge-tts elevenlabs
```

---

## 📊 System Requirements

### Required
- ✅ Python 3.8+
- ✅ Windows 10/11
- ✅ Google Chrome (for browser automation)

### Optional
- ChromeDriver (for YouTube, WhatsApp, Gmail)
- Tesseract OCR (for screen text reading)
- Microphone (for voice input)

### Python Packages
```bash
pip install pyautogui pywin32 psutil selenium pillow pytesseract
pip install whisper edge-tts elevenlabs  # For voice
pip install webdriver-manager  # For ChromeDriver
```

---

## 🎯 Quick Command Cheat Sheet

### Most Common Commands
```
System:
- "What's my CPU usage?"
- "Check battery"

Apps:
- "Open chrome"
- "Close notepad"

Music:
- "Play lofi hip hop"
- "Play relaxing piano"

Files:
- "Organize downloads"
- "Find Python files"

Messages:
- "Message John hello"
- "Email team@company.com"
```

---

## 🚀 Performance

- **Command Processing**: < 1 second
- **System Info**: Instant
- **App Launch**: 1-2 seconds
- **Browser Automation**: 5-10 seconds (opens browser)
- **File Organization**: 2-5 seconds (depends on file count)

---

**🎉 You're ready to control your laptop with JARVIS!**

Start with simple commands, then explore advanced features.

**Try now:**
```bash
python voice_controller.py
```

Then type: `play lofi hip hop` and watch the magic! ✨
