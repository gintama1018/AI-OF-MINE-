# 🗺️ ANANYA UI - File Relationships Guide

## 📊 How Everything Connects

```
index.html (Main Entry Point)
    │
    ├─── styles/
    │     ├─── main.css ────────────► Global styles, cursor, animations
    │     ├─── reactor.css ─────────► Arc Reactor core, rings, segments
    │     ├─── control-center.css ─► Control Center layout & panels
    │     └─── modal.css ───────────► Modal windows & forms
    │
    └─── js/
          ├─── cursor.js ─────────────► Cursor tracking & hover effects
          ├─── reactor.js ────────────► Arc Reactor click & animations
          ├─── control-center.js ─────► System stats & quick commands
          ├─── modal.js ──────────────► Modal open/close & templates
          ├─── commands.js ───────────► Process user commands
          ├─── api.js ────────────────► Backend communication
          └─── main.js ───────────────► Initialize all & keyboard shortcuts
```

---

## 🔄 Data Flow

### 1️⃣ Page Load Sequence
```
Browser loads index.html
    ↓
Load CSS files (styles/*)
    ↓
Load JS files in order:
  1. cursor.js     → Initialize cursor tracking
  2. reactor.js    → Setup Arc Reactor
  3. control-center.js → Load system stats UI
  4. modal.js      → Setup modal system
  5. commands.js   → Setup command handlers
  6. api.js        → Test backend connection
  7. main.js       → Initialize & shortcuts
    ↓
Page Ready! 🎉
```

### 2️⃣ User Clicks Arc Reactor
```
User clicks Arc Reactor
    ↓
reactor.js → activateControlCenter()
    ↓
Hide main screen
    ↓
Show "WELCOME SIR" (3 seconds)
    ↓
Show Control Center
    ↓
control-center.js → loadSystemStats()
    ↓
api.js → GET /api/stats
    ↓
Update UI with real data
```

### 3️⃣ User Types Command
```
User types "play music" + Enter
    ↓
commands.js → processCommand()
    ↓
Detect keyword "music"
    ↓
modal.js → open('music')
    ↓
Load music modal template
    ↓
User clicks "PLAY NOW"
    ↓
commands.js → playMusic()
    ↓
api.js → POST /api/music
    ↓
Show success notification
```

### 4️⃣ Real-time Stats Update
```
Every 5 seconds:
    ↓
control-center.js → updateStats()
    ↓
api.js → GET /api/stats
    ↓
Parse response { cpu, memory, disk, network }
    ↓
Update DOM elements:
  - #ccCpu, #cpuUsage
  - #ccRam, #memUsage
  - #storageUsage
  - #networkStatus
    ↓
Update progress bars
```

---

## 🎯 Component Dependencies

### cursor.js (Standalone)
```javascript
Dependencies: None
Exports: cursorHandler

Purpose:
  - Track mouse position
  - Add hover effects
  - Custom cursor styling
```

### reactor.js (Standalone)
```javascript
Dependencies: None
Exports: reactorHandler

Purpose:
  - Create reactor segments
  - Ripple effect on hover
  - Activate Control Center
  - Deactivate Control Center
```

### api.js (Standalone)
```javascript
Dependencies: None
Exports: API class

Purpose:
  - All backend HTTP calls
  - Connection testing
  - Error handling
```

### control-center.js
```javascript
Dependencies:
  - api.js (for stats)
  - cursor.js (refresh hover effects)
  - reactor.js (deactivate function)

Exports: controlCenterHandler

Purpose:
  - Load system stats UI
  - Load quick commands
  - Update stats periodically
  - Update time display
```

### modal.js
```javascript
Dependencies:
  - cursor.js (refresh hover effects)
  
Exports: modalHandler

Purpose:
  - Modal templates
  - Open/close modals
  - Handle outside clicks
  - Escape key handling
```

### commands.js
```javascript
Dependencies:
  - api.js (send commands)
  - modal.js (open modals)

Exports: commandHandler

Purpose:
  - Voice input toggle
  - Command processing
  - Route to correct handler
  - Show notifications
```

### main.js
```javascript
Dependencies:
  - All above handlers
  
Exports: ANANYA object (debug tools)

Purpose:
  - Initialize system
  - Keyboard shortcuts
  - Global error handling
  - Debug interface
```

---

## 📦 Module Pattern

### Handler Pattern
Every handler follows this pattern:

```javascript
class SomethingHandler {
    constructor() {
        // Store references to DOM elements
        this.element = document.getElementById('...');
        this.init();
    }

    init() {
        // Setup event listeners
        // Load initial data
    }

    // Public methods
    doSomething() {
        // Handler logic
    }
}

// Create global instance
const somethingHandler = new SomethingHandler();
```

### API Pattern
```javascript
class API {
    static async someAction(params) {
        return await this.call('/api/endpoint', 'POST', params);
    }
}

// Usage
const result = await API.someAction({ ... });
```

---

## 🔌 Backend Integration Points

### In api.js
```javascript
static BASE_URL = 'http://127.0.0.1:5000';

// All endpoints defined here:
static async getSystemStats()     → GET  /api/stats
static async playMusic(query)     → POST /api/music
static async sendMessage(...)     → POST /api/whatsapp
static async fileOperation(op)    → POST /api/files
// ... etc
```

### Expected Response Format
```javascript
// Success
{
    success: true,
    data: { ... },
    message: "Optional message"
}

// Error
{
    success: false,
    error: "Error message"
}
```

---

## 🎨 CSS Architecture

### main.css (Base Layer)
```css
/* Global resets & body */
*, body { ... }

/* Custom cursor */
.cursor { ... }

/* Scanline effect */
.scanline { ... }

/* Main screen layout */
.main-screen, .controls { ... }

/* Welcome screen */
.welcome-screen { ... }

/* Scrollbar styling */
::-webkit-scrollbar { ... }
```

### reactor.css (Component)
```css
/* Reactor container & core */
.arc-reactor-container, .reactor-core { ... }

/* Reactor rings */
.reactor-ring, .ring-1, .ring-2, .ring-3 { ... }

/* Animations */
@keyframes corePulse { ... }
@keyframes rotateRing { ... }
@keyframes rippleEffect { ... }
```

### control-center.css (Layout)
```css
/* Control Center structure */
.control-center, .cc-grid { ... }

/* Header with stats */
.cc-header, .cc-stats { ... }

/* Panels */
.cc-panel, .cc-center { ... }

/* List items */
.list-item { ... }

/* Progress bars */
.stat-line, .progress-bar { ... }
```

### modal.css (Overlay)
```css
/* Modal backdrop */
.modal { ... }

/* Modal content */
.modal-content, .modal-header { ... }

/* Form elements */
.input-field, .btn { ... }

/* Animations */
@keyframes modalFadeIn { ... }
@keyframes modalSlideIn { ... }
```

---

## 🚀 Execution Order

### On Page Load
```
1. HTML parsed
2. CSS loaded & applied
3. JS files executed in order:
   → cursor.js creates cursorHandler
   → reactor.js creates reactorHandler
   → control-center.js ready (waits for DOMContentLoaded)
   → modal.js creates modalHandler
   → commands.js creates commandHandler
   → api.js tests connection
   → main.js initializes & adds shortcuts
```

### On Arc Reactor Click
```
1. reactor.js detects click
2. Hide main-screen (add .hidden class)
3. Show welcome-screen (add .active class)
4. Wait 3 seconds
5. Hide welcome-screen
6. Show control-center (add .active class)
7. control-center.js loads stats
8. Stats update every 5 seconds
```

### On Command Input
```
1. User types + Enter
2. commands.js receives input
3. processCommand() analyzes text
4. Routes to appropriate handler:
   → modal.js (if UI action needed)
   → api.js (if backend action needed)
5. Show notification
6. Clear input
```

---

## 🔧 Extension Points

### Add New Command
**File**: `js/commands.js`
```javascript
// In processCommand()
else if (cmd.includes('your-keyword')) {
    modalHandler.open('your-feature');
}
```

### Add New Modal
**File**: `js/modal.js`
```javascript
// In modalTemplates
'your-feature': {
    title: 'YOUR FEATURE',
    content: `
        <div>Your HTML here</div>
        <button onclick="commandHandler.yourAction()">ACTION</button>
    `
}
```

### Add New API Endpoint
**File**: `js/api.js`
```javascript
static async yourAction(params) {
    return await this.call('/api/your-endpoint', 'POST', params);
}
```

### Add New Style
**File**: Choose appropriate CSS file
- **Global**: `styles/main.css`
- **Reactor**: `styles/reactor.css`
- **Control Center**: `styles/control-center.css`
- **Modals**: `styles/modal.css`

---

## 📚 File Size Reference

```
index.html              ~5 KB    (structure only)
styles/main.css         ~8 KB    (global styles)
styles/reactor.css      ~3 KB    (reactor animations)
styles/control-center.css ~5 KB  (layout)
styles/modal.css        ~4 KB    (modals & forms)
js/cursor.js           ~1 KB    (cursor tracking)
js/reactor.js          ~2 KB    (reactor logic)
js/control-center.js   ~5 KB    (stats & commands)
js/modal.js            ~8 KB    (modal templates)
js/commands.js         ~8 KB    (command handling)
js/api.js              ~6 KB    (API calls)
js/main.js             ~2 KB    (initialization)
───────────────────────────────
TOTAL                  ~57 KB   (uncompressed)
                       ~15 KB   (gzipped estimate)
```

---

## 🎯 Quick Reference

### Need to change colors?
→ `styles/main.css`

### Need to modify Arc Reactor animation?
→ `styles/reactor.css`

### Need to add new command?
→ `js/commands.js` + `js/modal.js`

### Need to add backend endpoint?
→ `js/api.js`

### Need to fix layout?
→ `styles/control-center.css`

### Need to change stats update frequency?
→ `js/control-center.js` (line with `setInterval`)

---

This guide should help you navigate and modify the codebase easily! 🚀
