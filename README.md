<p align="center">
  <img src="https://img.shields.io/badge/JARVIS-AI%20Assistant-00cfff?style=for-the-badge&logo=openai&logoColor=white" alt="JARVIS AI"/>
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Node.js-18+-green?style=for-the-badge&logo=node.js&logoColor=white" alt="Node.js"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License"/>
</p>

<h1 align="center">🤖 JARVIS - Ultimate AI Control System</h1>

<p align="center">
  <strong>A production-grade, modular AI Operating System for Windows with voice control, intelligent automation, and extensible plugin architecture.</strong>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/gist/patrickweaver/e2d3a9b6a1c7e6b5b5b6a7e8b9c0d1e2/raw/arc-reactor.gif" width="200" alt="Arc Reactor Animation"/>
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Architecture](#-architecture)
- [Features](#-features)
- [System Components](#-system-components)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Voice Commands](#-voice-commands)
- [Project Structure](#-project-structure)
- [Technology Stack](#-technology-stack)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

**JARVIS** is a fully-featured AI assistant inspired by Iron Man's JARVIS. It combines voice control, browser automation, system management, and intelligent task execution into a seamless desktop experience.

### ✨ Key Highlights

- 🎤 **Voice Activated** - Wake word detection ("Hey Jarvis")
- 🧠 **AI-Powered** - Google Gemini 2.5 Flash for natural language understanding
- 🤖 **Full Automation** - Browser, system, and file operations
- 🎨 **Arc Reactor UI** - Beautiful animated interface
- 🔌 **Plugin System** - Extensible architecture
- 🌐 **Multi-Platform** - Desktop (Electron) + Web + Native Python

---

## 🏗️ Architecture

### High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           🤖 JARVIS AI OS ARCHITECTURE                           │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│   ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐            │
│   │   🎤 Voice UI    │    │   🖥️ Desktop    │    │   🌐 Web UI     │            │
│   │   (Wake Word)   │    │   (Electron)    │    │   (React)       │            │
│   └────────┬────────┘    └────────┬────────┘    └────────┬────────┘            │
│            │                      │                      │                      │
│            └──────────────────────┼──────────────────────┘                      │
│                                   ▼                                             │
│   ┌─────────────────────────────────────────────────────────────────────────┐  │
│   │                        🎯 VOICE CONTROLLER                               │  │
│   │                   (Central Command Processing Hub)                       │  │
│   └─────────────────────────────────────────────────────────────────────────┘  │
│                                   │                                             │
│            ┌──────────────────────┼──────────────────────┐                     │
│            ▼                      ▼                      ▼                     │
│   ┌────────────────┐    ┌────────────────┐    ┌────────────────┐              │
│   │  🧠 AI/LLM     │    │  🗣️ STT/TTS    │    │  📝 Command    │              │
│   │  (Gemini)     │    │  (Whisper)     │    │  Interpreter   │              │
│   └───────┬────────┘    └───────┬────────┘    └───────┬────────┘              │
│           │                     │                     │                        │
│           └─────────────────────┼─────────────────────┘                        │
│                                 ▼                                              │
│   ┌─────────────────────────────────────────────────────────────────────────┐  │
│   │                      🤖 AUTOMATION LAYER                                 │  │
│   ├─────────────────────────────────────────────────────────────────────────┤  │
│   │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │  │
│   │  │ 🌐 Browser│  │ 🖥️ System│  │ 📁 Files │  │ 📧 Email │  │ 🎵 Music │   │  │
│   │  │ YouTube  │  │ Apps     │  │ Manager  │  │ Gmail    │  │ Spotify  │   │  │
│   │  │ WhatsApp │  │ Monitor  │  │ Organize │  │ Calendar │  │ YouTube  │   │  │
│   │  └──────────┘  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │  │
│   └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                                  │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Voice Processing Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🎤 VOICE PROCESSING PIPELINE                              │
└─────────────────────────────────────────────────────────────────────────────────┘

    ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐
    │ 🎙️ Audio  │───▶│ 🔊 STT    │───▶│ 🧠 LLM    │───▶│ 🎯 Intent │
    │  Input    │    │ (Whisper) │    │ (Gemini)  │    │ Parsing   │
    └───────────┘    └───────────┘    └───────────┘    └───────────┘
                                                              │
    ┌───────────┐    ┌───────────┐    ┌───────────┐           │
    │ 🔊 TTS    │◀───│ 📝 Response│◀───│ ⚡ Execute│◀──────────┘
    │ (Edge)    │    │ Generate  │    │ Automation│
    └───────────┘    └───────────┘    └───────────┘
```

### Service Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          📦 MICROSERVICES ARCHITECTURE                           │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │                            SERVICES LAYER                                 │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                           │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │   │
│  │  │     AI      │  │   Browser   │  │   System    │  │   Speech    │      │   │
│  │  ├─────────────┤  ├─────────────┤  ├─────────────┤  ├─────────────┤      │   │
│  │  │ • LLM       │  │ • YouTube   │  │ • Apps      │  │ • STT       │      │   │
│  │  │ • Gemini    │  │ • WhatsApp  │  │ • Monitor   │  │ • TTS       │      │   │
│  │  │ • Intent    │  │ • Gmail     │  │ • Files     │  │ • Whisper   │      │   │
│  │  │ • Context   │  │ • Selenium  │  │ • Control   │  │ • Edge TTS  │      │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘      │   │
│  │                                                                           │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │   │
│  │  │   Memory    │  │  Calendar   │  │    Music    │  │ Perception  │      │   │
│  │  ├─────────────┤  ├─────────────┤  ├─────────────┤  ├─────────────┤      │   │
│  │  │ • ChromaDB  │  │ • Google    │  │ • Spotify   │  │ • Vision    │      │   │
│  │  │ • Vector    │  │ • Events    │  │ • Playback  │  │ • OCR       │      │   │
│  │  │ • RAG       │  │ • Reminders │  │ • Controls  │  │ • Screen    │      │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘      │   │
│  │                                                                           │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Features

### ✅ Core Features (Implemented)

| Category | Feature | Status |
|----------|---------|--------|
| 🎤 **Voice** | Wake word detection ("Hey Jarvis") | ✅ Working |
| 🎤 **Voice** | Continuous conversation mode | ✅ Working |
| 🎤 **Voice** | Speech-to-Text (Whisper) | ✅ Working |
| 🎤 **Voice** | Text-to-Speech (Edge TTS) | ✅ Working |
| 🧠 **AI** | Natural language understanding | ✅ Working |
| 🧠 **AI** | Intent classification | ✅ Working |
| 🧠 **AI** | Context awareness | ✅ Working |
| 🌐 **Browser** | YouTube music playback | ✅ Working |
| 🌐 **Browser** | WhatsApp messaging | ✅ Working |
| 🌐 **Browser** | Gmail automation | ✅ Working |
| 🌐 **Browser** | Google search | ✅ Working |
| 🖥️ **System** | App launch/close | ✅ Working |
| 🖥️ **System** | System monitoring | ✅ Working |
| 🖥️ **System** | File management | ✅ Working |
| 🎨 **UI** | Arc Reactor animation | ✅ Working |
| 🎨 **UI** | Desktop overlay | ✅ Working |
| 🎵 **Music** | Spotify integration | ✅ Working |
| 📅 **Calendar** | Event creation | ✅ Working |

### 🌐 Browser Automation

```
┌─────────────────────────────────────────────────────────────────┐
│                   🌐 BROWSER AUTOMATION ENGINE                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   "Play lofi music"                                             │
│         │                                                        │
│         ▼                                                        │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐         │
│   │  YouTube    │───▶│  Search     │───▶│  Auto-Play  │         │
│   │  Opens      │    │  Query      │    │  First      │         │
│   └─────────────┘    └─────────────┘    └─────────────┘         │
│                                                                  │
│   "Message John Hello"                                          │
│         │                                                        │
│         ▼                                                        │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐         │
│   │  WhatsApp   │───▶│  Find       │───▶│  Send       │         │
│   │  Web Opens  │    │  Contact    │    │  Message    │         │
│   └─────────────┘    └─────────────┘    └─────────────┘         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 🎨 UI Themes (Multi-Universe System)

```
┌───────────────────────────────────────────────────────────────────────────────┐
│                          🌌 MULTI-UNIVERSE WORKSPACES                          │
├───────────────────────────────────────────────────────────────────────────────┤
│                                                                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │   🌌 SPACE   │  │   🌊 OCEAN  │  │    🔥 FIRE   │  │   🌲 FOREST │          │
│  │   Cyan/Blue │  │  Aqua/Teal  │  │  Orange/Red │  │  Green/Moss │          │
│  │   50 stars  │  │  60 bubbles │  │  80 sparks  │  │  70 leaves  │          │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘          │
│                                                                                │
│                          ┌─────────────┐                                      │
│                          │  🌸 SAKURA   │                                      │
│                          │  Pink/Purple│                                      │
│                          │  90 petals  │                                      │
│                          └─────────────┘                                      │
│                                                                                │
└───────────────────────────────────────────────────────────────────────────────┘
```

---

## 📦 System Components

### Native Assistant (Python)

The core AI assistant running as a native Python application:

```python
# Main components
├── jarvis_main.py          # Main entry point
├── wake_word_engine.py     # "Hey Jarvis" detection
├── voice_processor.py      # Voice command processing
├── jarvis_ui.py            # Arc Reactor UI (Tkinter)
└── context_engine.py       # Conversation context
```

### Services Layer

Microservices architecture for different functionalities:

```
services/
├── ai/                # AI/LLM integration
├── automation/        # System automation
│   ├── app_control.py
│   ├── browser/
│   │   └── youtube.py
│   │   └── whatsapp.py
│   ├── command_interpreter.py
│   ├── file_manager.py
│   ├── input_control.py
│   ├── screen_control.py
│   ├── system_monitor.py
│   └── voice_controller.py
├── browser/           # Browser automation
├── calendar/          # Calendar integration
├── email/             # Email services
├── intelligence/      # STT/TTS engines
├── memory/            # Long-term memory (ChromaDB)
├── music/             # Spotify integration
├── perception/        # Vision/OCR
└── speech/            # Voice services
```

### Desktop Application (Electron + React)

Modern desktop interface with:

```
apps/desktop/
├── src/
│   ├── main/          # Electron main process
│   └── renderer/      # React UI
├── public/
└── package.json
```

---

## ⚙️ Installation

### Prerequisites

- **Python 3.11+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **Chrome Browser** - For browser automation
- **Windows 10/11** - Primary supported platform

### Quick Install

```bash
# Clone the repository
git clone https://github.com/gintama1018/AI-OF-MINE-.git
cd AI-OF-MINE-

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows

# Install Python dependencies
pip install -r jarvis/requirements.txt

# Install Node.js dependencies
cd jarvis
npm install
```

### Environment Setup

Create a `.env` file in the `jarvis` directory:

```env
# AI Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# Spotify (Optional)
SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret

# ElevenLabs TTS (Optional)
ELEVENLABS_API_KEY=your_elevenlabs_key
```

---

## 🚀 Quick Start

### Method 1: Native Assistant (Recommended)

```bash
# Navigate to native assistant
cd jarvis/native_assistant

# Run JARVIS
python jarvis_main.py
```

### Method 2: Voice Controller (CLI)

```bash
# Navigate to automation services
cd jarvis/services/automation

# Run voice controller
python voice_controller.py
```

### Method 3: Batch Script

```bash
# Run the batch script
START_JARVIS.bat
```

---

## 🎤 Voice Commands

### System Commands

| Command | Action |
|---------|--------|
| "What's my CPU usage?" | Shows CPU percentage |
| "Show memory info" | Displays RAM usage |
| "Check battery" | Battery status |
| "System info" | Complete system summary |

### Application Control

| Command | Action |
|---------|--------|
| "Open Chrome" | Launch Chrome browser |
| "Open Notepad" | Launch Notepad |
| "Open VS Code" | Launch Visual Studio Code |
| "Close Chrome" | Close Chrome application |

### Music & Media

| Command | Action |
|---------|--------|
| "Play lofi hip hop" | Play on YouTube |
| "Play songs by Coldplay" | Search and play artist |
| "Play workout music" | Genre-based playback |
| "Play my playlist" | Spotify integration |

### Messaging

| Command | Action |
|---------|--------|
| "Message John Hello" | Send WhatsApp message |
| "Send email to john@email.com" | Send Gmail |
| "Check my emails" | Read unread emails |

### Productivity

| Command | Action |
|---------|--------|
| "Create event tomorrow 10am Meeting" | Calendar event |
| "What's on my calendar?" | View schedule |
| "Remind me in 1 hour" | Set reminder |
| "Summarize this text" | AI summarization |

---

## 📂 Project Structure

```
AI-OF-MINE/
├── 📁 jarvis/                      # Main project directory
│   ├── 📁 native_assistant/        # Native Python assistant
│   │   ├── jarvis_main.py          # Main entry point
│   │   ├── jarvis_ui.py            # Arc Reactor UI
│   │   ├── voice_processor.py      # Voice processing
│   │   └── wake_word_engine.py     # Wake word detection
│   │
│   ├── 📁 services/                # Microservices
│   │   ├── 📁 ai/                  # AI services
│   │   ├── 📁 automation/          # Automation services
│   │   ├── 📁 browser/             # Browser automation
│   │   ├── 📁 calendar/            # Calendar service
│   │   ├── 📁 email/               # Email service
│   │   ├── 📁 intelligence/        # STT/TTS services
│   │   ├── 📁 memory/              # Memory service
│   │   ├── 📁 music/               # Music service
│   │   └── 📁 speech/              # Speech service
│   │
│   ├── 📁 apps/                    # Applications
│   │   └── 📁 desktop/             # Electron app
│   │
│   ├── 📁 packages/                # Shared packages
│   │   ├── 📁 core/                # Core functionality
│   │   └── 📁 plugins/             # Plugin system
│   │
│   ├── 📁 plugins/                 # Plugin directory
│   │   ├── 📁 core-plugins/        # Built-in plugins
│   │   └── 📁 community/           # Community plugins
│   │
│   ├── 📁 ananya-react/            # React web interface
│   ├── 📁 config/                  # Configuration
│   ├── 📁 docs/                    # Documentation
│   ├── 📁 infrastructure/          # Docker/K8s configs
│   ├── 📁 tests/                   # Test suites
│   └── 📁 ui/                      # UI components
│
├── 📁 jarvis_memory/               # Persistent memory (ChromaDB)
├── 📄 requirements.txt             # Python dependencies
└── 📄 README.md                    # This file
```

---

## 🛠️ Technology Stack

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            🛠️ TECHNOLOGY STACK                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                              FRONTEND                                      │  │
│  ├───────────────────────────────────────────────────────────────────────────┤  │
│  │  • React 18          • TypeScript         • Tailwind CSS                  │  │
│  │  • Electron          • Framer Motion      • Tkinter (Native)              │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                                                                  │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                              BACKEND                                       │  │
│  ├───────────────────────────────────────────────────────────────────────────┤  │
│  │  • Python 3.11+      • FastAPI            • Flask                         │  │
│  │  • Node.js 18+       • WebSocket          • Redis                         │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                                                                  │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                            AI & ML                                         │  │
│  ├───────────────────────────────────────────────────────────────────────────┤  │
│  │  • Google Gemini 2.5 Flash    • OpenAI Whisper (STT)                      │  │
│  │  • ElevenLabs TTS             • Edge TTS                                   │  │
│  │  • ChromaDB (Vector Store)    • LangChain                                 │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                                                                  │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                          AUTOMATION                                        │  │
│  ├───────────────────────────────────────────────────────────────────────────┤  │
│  │  • Selenium WebDriver         • PyAutoGUI                                  │  │
│  │  • Chrome DevTools Protocol   • Windows API                                │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                                                                  │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                        INFRASTRUCTURE                                      │  │
│  ├───────────────────────────────────────────────────────────────────────────┤  │
│  │  • Docker             • PostgreSQL         • Redis Streams                 │  │
│  │  • Kubernetes         • Terraform          • Prometheus                    │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                                                                  │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🗺️ Roadmap

### ✅ Phase 1: Foundation (Completed)
- [x] Voice control system
- [x] Wake word detection
- [x] Browser automation
- [x] System control
- [x] Arc Reactor UI

### 🔄 Phase 2: Enhanced AI (In Progress)
- [x] Gemini AI integration
- [x] Context-aware conversations
- [ ] Multi-turn dialogue memory
- [ ] Personalized responses

### 📋 Phase 3: Advanced Features (Planned)
- [ ] Computer vision integration
- [ ] Advanced screen analysis
- [ ] Multi-monitor support
- [ ] Mobile companion app

### 🚀 Phase 4: Enterprise (Future)
- [ ] Multi-user support
- [ ] Cloud synchronization
- [ ] Plugin marketplace
- [ ] API access

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

See [CONTRIBUTING.md](jarvis/CONTRIBUTING.md) for detailed guidelines.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](jarvis/LICENSE) file for details.

---

## 🙏 Acknowledgments

- **OpenAI Whisper** - Speech recognition
- **Google Gemini** - AI capabilities
- **Selenium** - Browser automation
- **Electron** - Desktop application framework
- **Iron Man** - Inspiration for JARVIS

---

<p align="center">
  <strong>Built with ❤️ by the JARVIS Team</strong>
</p>

<p align="center">
  <a href="https://github.com/gintama1018/AI-OF-MINE-">
    <img src="https://img.shields.io/github/stars/gintama1018/AI-OF-MINE-?style=social" alt="GitHub Stars"/>
  </a>
</p>
