"""
🎯 Quick JARVIS Test with UI
Tests the complete system with Picture-in-Picture overlay
"""

print("=" * 80)
print("🤖 JARVIS UI INTEGRATION TEST")
print("=" * 80)
print("\n📋 What this test does:")
print("   1. Starts JARVIS with UI overlay")
print("   2. Simulates voice commands (no mic needed)")
print("   3. Shows UI updating in real-time")
print("\n💡 You should see:")
print("   ✓ Small overlay window (bottom-right)")
print("   ✓ Stays on top while JARVIS works")
print("   ✓ Animated orb changes color:")
print("      - GREEN when listening")
print("      - ORANGE when thinking")
print("      - BLUE when speaking")
print("   ✓ Drag it around to reposition")
print("\n⚠️ Close the UI window to stop the test")
print("\n" + "=" * 80)

input("\nPress ENTER to start JARVIS...")

import sys
import os
from pathlib import Path

# Add jarvis to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Load environment
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / '.env')

print("\n✅ Importing JARVIS...")
from native_assistant.voice_processor import VoiceProcessor
import time

print("✅ Creating JARVIS with UI...")
jarvis = VoiceProcessor(enable_ui=True)

print("✅ JARVIS ready! UI overlay should appear.\n")
print("🎬 Simulating voice interaction...\n")

# Simulate conversation
actions = [
    (2, "Idle state", lambda: (jarvis.ui.set_idle(), jarvis.ui.update_ui())),
    (2, "Waking up", lambda: (jarvis.ui.set_active(), jarvis.ui.update_ui())),
    (3, "Listening for command", lambda: (jarvis.ui.set_listening(), jarvis.ui.update_ui())),
    (2, "Processing: Open Chrome", lambda: (jarvis.ui.set_processing("Open Chrome"), jarvis.ui.update_ui())),
    (3, "Speaking response", lambda: (jarvis.ui.set_speaking("Opening Chrome, sir."), jarvis.ui.update_ui())),
    (2, "Listening again", lambda: (jarvis.ui.set_listening(), jarvis.ui.update_ui())),
    (2, "Processing: Search AI", lambda: (jarvis.ui.set_processing("Search for artificial intelligence"), jarvis.ui.update_ui())),
    (3, "Speaking", lambda: (jarvis.ui.set_speaking("Searching for artificial intelligence, sir."), jarvis.ui.update_ui())),
    (3, "Back to idle", lambda: (jarvis.ui.set_idle(), jarvis.ui.update_ui())),
]

for duration, description, action in actions:
    print(f"   → {description}")
    action()
    time.sleep(duration)

print("\n✅ Test complete!")
print("\n🎯 FEATURES TESTED:")
print("   ✅ UI overlay creation")
print("   ✅ Picture-in-Picture mode (always on top)")
print("   ✅ State synchronization")
print("   ✅ Animated orb")
print("   ✅ Text updates")
print("\n💡 The UI stays open - try dragging it!")
print("   Close the window to exit.\n")

# Keep alive
try:
    while True:
        if jarvis.ui_ready:
            jarvis.ui.update_ui()
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\n👋 Test ended")
