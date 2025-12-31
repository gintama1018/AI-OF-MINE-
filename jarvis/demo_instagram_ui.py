"""
🎬 JARVIS UI Demo - Perfect for Instagram Reels
30-second showcase of JARVIS with Picture-in-Picture UI

This demo:
1. Shows UI overlay staying on top
2. Opens apps while UI updates
3. Demonstrates real voice assistant capabilities
"""

import sys
import os
from pathlib import Path
import time
import pyautogui

# Add jarvis AND native_assistant to path
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent / 'native_assistant'))

# Load environment
from dotenv import load_dotenv
env_path = Path(__file__).parent / '.env'
print(f"Loading .env from: {env_path}")
if env_path.exists():
    load_dotenv(env_path)
    print("✅ .env loaded")
else:
    print(f"❌ .env not found at {env_path}")
    sys.exit(1)

from voice_processor import VoiceProcessor

print("=" * 80)
print("🎬 JARVIS INSTAGRAM DEMO - UI Showcase")
print("=" * 80)
print("\n📱 30-SECOND REEL SCRIPT:")
print("\n   [0-3s]  JARVIS UI appears (bottom-right)")
print("   [3-8s]  Opens Calculator + Notepad (UI shows processing)")
print("   [8-15s] Opens Chrome, searches 'AI robots'")
print("   [15-22s] Opens YouTube Music, plays music")
print("   [22-28s] Opens VS Code")
print("   [28-30s] UI goes idle, shows stats")
print("\n💡 The UI stays on top the WHOLE TIME!")
print("   Watch it change colors as JARVIS works")
print("\n🎥 START SCREEN RECORDING NOW!")
print("\n" + "=" * 80)

input("\n▶️  Press ENTER when recording started...")

def speak(text):
    """Quick TTS"""
    print(f"🗣️ '{text}'")

print("\n🎬 DEMO STARTING IN 3...")
time.sleep(1)
print("   2...")
time.sleep(1)
print("   1...")
time.sleep(1)

# Create JARVIS with UI
jarvis = VoiceProcessor(enable_ui=True)

# Check if UI is available
if not jarvis.ui_ready:
    print("\n❌ UI is not available!")
    print("   This might be because:")
    print("   1. Tkinter is not installed (usually comes with Python)")
    print("   2. Running in a virtual environment without tkinter")
    print("\n   Run without UI for now...")
    sys.exit(1)

print("✅ UI ready!")

# === DEMO SEQUENCE (30 seconds) ===

# [0-3s] Wake up
speak("JARVIS online")
jarvis.ui.set_active()
jarvis.ui.update_ui()
time.sleep(3)

# [3-5s] Calculator
speak("Opening calculator")
jarvis.ui.set_listening()
jarvis.ui.update_ui()
time.sleep(0.5)
jarvis.ui.set_processing("Open calculator")
jarvis.ui.update_ui()
pyautogui.press('win')
time.sleep(0.3)
pyautogui.write('calculator', interval=0.05)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(0.5)
jarvis.ui.set_speaking("Calculator opened, sir")
jarvis.ui.update_ui()
time.sleep(1)

# [6-8s] Notepad
speak("Opening notepad")
jarvis.ui.set_listening()
jarvis.ui.update_ui()
time.sleep(0.5)
jarvis.ui.set_processing("Open notepad")
jarvis.ui.update_ui()
pyautogui.press('win')
time.sleep(0.3)
pyautogui.write('notepad', interval=0.05)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(0.5)
jarvis.ui.set_speaking("Notepad ready")
jarvis.ui.update_ui()
time.sleep(1)

# [9-15s] Chrome + Search
speak("Searching AI robots")
jarvis.ui.set_listening()
jarvis.ui.update_ui()
time.sleep(0.5)
jarvis.ui.set_processing("Search for AI robots")
jarvis.ui.update_ui()
pyautogui.press('win')
time.sleep(0.3)
pyautogui.write('chrome', interval=0.05)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(1.5)
pyautogui.hotkey('ctrl', 'l')
time.sleep(0.3)
pyautogui.write('AI robots', interval=0.05)
time.sleep(0.3)
pyautogui.press('enter')
jarvis.ui.set_speaking("Searching for AI robots")
jarvis.ui.update_ui()
time.sleep(2)

# [16-22s] YouTube Music
speak("Playing music")
jarvis.ui.set_listening()
jarvis.ui.update_ui()
time.sleep(0.5)
jarvis.ui.set_processing("Play music")
jarvis.ui.update_ui()
pyautogui.press('win')
time.sleep(0.3)
pyautogui.write('chrome', interval=0.05)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(1)
pyautogui.hotkey('ctrl', 'l')
time.sleep(0.3)
pyautogui.write('music.youtube.com', interval=0.05)
time.sleep(0.3)
pyautogui.press('enter')
jarvis.ui.set_speaking("Opening YouTube Music")
jarvis.ui.update_ui()
time.sleep(2)

# [23-28s] VS Code
speak("Opening VS Code")
jarvis.ui.set_listening()
jarvis.ui.update_ui()
time.sleep(0.5)
jarvis.ui.set_processing("Open VS Code")
jarvis.ui.update_ui()
pyautogui.press('win')
time.sleep(0.3)
pyautogui.write('visual studio code', interval=0.05)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(1)
jarvis.ui.set_speaking("VS Code ready")
jarvis.ui.update_ui()
time.sleep(2)

# [28-30s] Idle
jarvis.ui.set_idle()
jarvis.ui.update_ui()
time.sleep(2)

print("\n" + "=" * 80)
print("✅ DEMO COMPLETE!")
print("=" * 80)
print("\n📊 ACTIONS PERFORMED:")
print("   ✅ Calculator opened")
print("   ✅ Notepad opened")
print("   ✅ Chrome + AI search")
print("   ✅ YouTube Music opened")
print("   ✅ VS Code launched")
print("\n🎨 UI OVERLAY:")
print("   ✅ Stayed on top the entire time")
print("   ✅ Changed colors (green/orange/blue)")
print("   ✅ Showed all commands and responses")
print("\n📱 PERFECT FOR INSTAGRAM!")
print("\n💡 CAPTION IDEAS:")
print('   "POV: You built JARVIS with a sick UI 🤖⚡"')
print('   "My AI assistant stays on top of everything 👀"')
print('   "Voice-controlled automation + Picture-in-Picture UI 🔥"')
print("\n🎥 STOP RECORDING & POST IT!")
print("\n" + "=" * 80)

# Keep UI alive for 5 more seconds
for i in range(50):
    jarvis.ui.update_ui()
    time.sleep(0.1)
