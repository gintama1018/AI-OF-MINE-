# JARVIS Project Directory Structure

```
📁 jarvis/
│
├── 📱 apps/                          # Applications
│   ├── desktop/                      # Electron Desktop App
│   │   ├── src/
│   │   │   ├── main/                # Electron Main Process
│   │   │   │   ├── main.js         # Main entry point
│   │   │   │   └── preload.js      # Preload script (IPC bridge)
│   │   │   └── renderer/            # React Frontend
│   │   │       ├── components/      # UI Components
│   │   │       │   ├── VoiceOrb.tsx
│   │   │       │   ├── StatusIndicator.tsx
│   │   │       │   └── ConversationPanel.tsx
│   │   │       ├── store/           # State Management
│   │   │       │   └── jarvisStore.ts
│   │   │       ├── App.tsx
│   │   │       ├── main.tsx
│   │   │       └── index.css
│   │   ├── index.html
│   │   ├── vite.config.ts
│   │   └── package.json
│   └── web/                         # Future Web Interface
│
├── 📦 packages/                      # Shared Packages
│   ├── core/                        # Core Orchestration
│   │   ├── event_bus.py            # Event Bus (Redis Streams)
│   │   ├── security.py             # JWT, Encryption, Permissions
│   │   ├── config.py               # Configuration Management
│   │   ├── __init__.py
│   │   ├── requirements.txt
│   │   └── package.json
│   ├── plugins/                     # Plugin Framework
│   │   ├── manifest.py             # Plugin Manifest Schema
│   │   ├── __init__.py
│   │   └── package.json
│   ├── cli/                         # Developer CLI
│   │   ├── index.js                # CLI Implementation
│   │   └── package.json
│   ├── ui-components/               # Shared React Components
│   └── shared/                      # Shared Utilities
│
├── ⚙️ services/                      # Microservices
│   ├── api/                         # Main API Gateway (FastAPI)
│   ├── speech/                      # STT/TTS Service
│   │   └── (Whisper, Deepgram, ElevenLabs, Coqui)
│   ├── memory/                      # Memory & RAG
│   │   └── (Vector DB, Embeddings, Long-term Memory)
│   ├── perception/                  # Vision & OCR
│   │   └── (Computer Vision, Screenshot, OCR)
│   └── automation/                  # Task Automation
│       └── (Workflows, Scheduling, Integrations)
│
├── 🔌 plugins/                       # Plugin System
│   ├── core-plugins/                # Built-in Plugins
│   │   └── (system, files, apps, web, clipboard, etc.)
│   └── community/                   # Community Plugins
│       └── (Your custom plugins go here)
│
├── 🏗️ infrastructure/                # Infrastructure as Code
│   ├── docker/                      # Docker Configurations
│   │   ├── Dockerfile.api
│   │   ├── Dockerfile.speech
│   │   └── prometheus.yml
│   ├── k8s/                         # Kubernetes Manifests
│   └── terraform/                   # Terraform Scripts
│
├── ⚙️ config/                        # Configuration
│   └── default.yaml                 # Default Configuration
│
├── 📖 docs/                          # Documentation
│   ├── architecture/                # Architecture Docs
│   │   └── overview.md             # System Architecture Guide
│   ├── api/                         # API Documentation
│   └── plugins/                     # Plugin Development
│       └── development-guide.md    # Plugin Tutorial
│
├── 📄 Root Files
│   ├── package.json                 # Monorepo Config (Turborepo)
│   ├── turbo.json                   # Build Pipeline
│   ├── docker-compose.yml           # Dev Environment Stack
│   ├── .env.example                 # Environment Template
│   ├── .gitignore                   # Git Ignore Rules
│   ├── .eslintrc.json              # ESLint Config
│   ├── .prettierrc                 # Prettier Config
│   │
│   ├── README.md                    # 👈 Start Here!
│   ├── GETTING_STARTED.md          # Setup Guide
│   ├── ROADMAP.md                  # 24-Month Plan
│   ├── PROJECT_SUMMARY.md          # This Summary
│   ├── CONTRIBUTING.md             # Contribution Guide
│   └── LICENSE                     # MIT License
│
└── 🧪 tests/                        # Tests (Future)

```

## 📌 Key Files to Know

### 🚀 Getting Started
1. **README.md** - Project overview and quick start
2. **GETTING_STARTED.md** - Detailed setup instructions
3. **PROJECT_SUMMARY.md** - What's been built and what's next

### 🏗️ Architecture
4. **docs/architecture/overview.md** - System architecture
5. **packages/core/event_bus.py** - Event-driven backbone
6. **docker-compose.yml** - Full development stack

### 🔌 Plugin Development
7. **docs/plugins/development-guide.md** - How to create plugins
8. **packages/plugins/manifest.py** - Plugin schema
9. **packages/cli/index.js** - CLI tool for scaffolding

### 🔒 Security
10. **packages/core/security.py** - JWT, encryption, permissions
11. **.env.example** - Required environment variables

### 💻 Desktop App
12. **apps/desktop/src/main/main.js** - Electron main process
13. **apps/desktop/src/renderer/App.tsx** - React UI
14. **apps/desktop/src/renderer/store/jarvisStore.ts** - State management

### ⚙️ Configuration
15. **config/default.yaml** - Application configuration
16. **packages/core/config.py** - Config loader

## 📊 File Count Summary

- **Total Files Created**: ~50+
- **Python Files**: 8 core implementations
- **TypeScript/JavaScript**: 15+ UI & tooling files
- **Configuration**: 10+ config files
- **Documentation**: 6 comprehensive guides
- **Infrastructure**: Docker Compose + configs

## 🎯 Navigation Guide

### Want to...

**Understand the system?**
→ Read `README.md` then `docs/architecture/overview.md`

**Start development?**
→ Follow `GETTING_STARTED.md`

**Create a plugin?**
→ Read `docs/plugins/development-guide.md`
→ Run `npx jarvis-cli init my-plugin`

**Configure the app?**
→ Copy `.env.example` to `.env`
→ Edit `config/default.yaml`

**Work on the desktop app?**
→ Go to `apps/desktop/`
→ Check `src/main/` for backend
→ Check `src/renderer/` for frontend

**Understand plugins?**
→ Read `packages/plugins/manifest.py`
→ Look at examples in `plugins/core-plugins/`

**Set up infrastructure?**
→ Check `docker-compose.yml`
→ Review `infrastructure/docker/`

**Contribute?**
→ Read `CONTRIBUTING.md`
→ Check `ROADMAP.md` for priorities

## 🔍 Quick Reference

### Commands
```bash
# Install dependencies
npm install

# Start development
npm run dev

# Create plugin
npx jarvis-cli init <name>

# Start services
docker-compose up -d

# Run tests
npm test
```

### Important Directories
- `apps/desktop/` - Desktop application
- `packages/core/` - Core systems
- `packages/plugins/` - Plugin framework
- `services/` - Microservices
- `docs/` - Documentation

### Configuration Files
- `.env` - Environment variables
- `config/default.yaml` - App config
- `package.json` - Monorepo config
- `docker-compose.yml` - Services

---

**Pro Tip**: Keep this file handy as a quick reference map of the entire project!
