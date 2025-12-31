"""
Quick test for minimal UI integration
"""

from jarvis_ui import JarvisUI
import time

print("🧪 Testing Minimal Arc Reactor Integration")
print("="*60)

# Create UI
ui = JarvisUI(width=480, height=480, topmost=True)

# Set callback
def test_callback():
    print("✅ Reactor clicked! Callback working!")
    ui.set_listening()
    
    # Simulate processing
    time.sleep(2)
    ui.set_idle()

ui.set_click_callback(test_callback)

print("\n✅ UI Created")
print("   - Window: 480x480")
print("   - Callback: Set")
print("   - Click reactor to test!\n")

# Run
try:
    ui.run()
except KeyboardInterrupt:
    print("\n👋 Test complete!")
    ui.close()
