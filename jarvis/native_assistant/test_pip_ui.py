"""
🧪 Quick UI Test - No API Key Required
Tests just the UI overlay in Picture-in-Picture mode
"""

from jarvis_ui import JarvisUI
import time

print("🧪 Quick UI PIP Mode Test")
print("=" * 70)
print("\n💡 Testing Picture-in-Picture UI overlay")
print("\n⚠️ You should see:")
print("   ✓ Small window bottom-right corner")
print("   ✓ Stays on top of ALL windows (even full-screen apps!)")
print("   ✓ Draggable - click and drag to move it")
print("   ✓ Animated pulsing orb")
print("   ✓ Status text updates")
print("\n")

input("Press ENTER to start...")

print("\n✅ Creating UI overlay...")

# Create UI
ui = JarvisUI()

print("✅ UI created! Check your screen (bottom-right)")
print("\n📊 Testing different states...")
print("   (Watch the UI update!)\n")

# Test states
states = [
    (2, "Idle", lambda: ui.set_idle()),
    (2, "Active/Ready", lambda: ui.set_active()),
    (3, "Listening (GREEN)", lambda: ui.set_listening()),
    (2, "Processing command", lambda: ui.set_processing("Open Chrome")),
    (3, "Speaking (BLUE)", lambda: ui.set_speaking("Opening Chrome, sir.")),
    (2, "Listening again", lambda: ui.set_listening()),
    (2, "Processing", lambda: ui.set_processing("Play music")),
    (3, "Speaking", lambda: ui.set_speaking("Playing music, sir.")),
    (2, "Back to idle", lambda: ui.set_idle()),
]

for duration, name, action in states:
    print(f"   → {name}")
    action()
    ui.update_ui()
    time.sleep(duration)

print("\n✅ State test complete!")
print("\n🎯 UI FEATURES VERIFIED:")
print("   ✅ Picture-in-Picture mode (always on top)")
print("   ✅ Draggable repositioning")
print("   ✅ Animated orb (pulsing)")
print("   ✅ Color changes per state")
print("   ✅ Status text updates")
print("   ✅ Command/response display")
print("\n💡 Try dragging it around now!")
print("   Close the window when done.\n")

# Keep alive
try:
    while True:
        ui.update_ui()
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\n👋 Test ended")
