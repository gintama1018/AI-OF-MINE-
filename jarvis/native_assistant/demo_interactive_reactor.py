"""
🎯 INTERACTIVE ARC REACTOR DEMO
Shows the new click/double-click controls
"""

import sys
import time
from jarvis_ui import JarvisUI

def mic_activated():
    """Callback when reactor is clicked"""
    print("\n🎤 MIC ACTIVATED!")
    print("   → Start listening for voice command...")
    ui.set_listening()

print("⚡ INTERACTIVE ARC REACTOR DEMO")
print("=" * 60)
print("\n🎯 NEW CONTROLS:")
print("   - SINGLE CLICK on reactor = Activate mic")
print("   - DOUBLE CLICK on reactor = Toggle widgets")
print("   - DRAG = Move window")
print("\n🔥 Starting in clean mode (just reactor)...\n")

input("Press ENTER to start...")

# Create UI
ui = JarvisUI()

# Set mic callback
ui.set_click_callback(mic_activated)

print("\n✅ Arc reactor online!")
print("\n📋 TRY THIS:")
print("   1. Notice the clean reactor (no widgets)")
print("   2. SINGLE CLICK on reactor → Mic activates (green)")
print("   3. DOUBLE CLICK on reactor → Widgets appear")
print("   4. DOUBLE CLICK again → Widgets hide")
print("   5. DRAG it around the screen")
print("\n   Press Ctrl+C to exit\n")

try:
    # Demo sequence
    time.sleep(2)
    
    # Show listening state
    print("   → Simulating listening...")
    ui.set_listening()
    for _ in range(30):
        ui.update_ui()
        time.sleep(0.1)
    
    # Back to idle
    print("   → Back to idle")
    ui.set_idle()
    for _ in range(20):
        ui.update_ui()
        time.sleep(0.1)
    
    print("\n✅ Now try clicking yourself!")
    print("   (Single click = mic, Double click = widgets)\n")
    
    # Keep running
    while True:
        ui.update_ui()
        time.sleep(0.033)  # 30 FPS

except KeyboardInterrupt:
    print("\n\n👋 Arc reactor offline")
    ui.close()
