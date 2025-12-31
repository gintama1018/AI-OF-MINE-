"""
🧪 Test JARVIS with UI Integration
Tests the Picture-in-Picture UI overlay with the main system
"""

import sys
import time
from pathlib import Path

# Add parent to path
sys.path.append(str(Path(__file__).parent.parent))

print("🧪 Testing JARVIS UI Integration")
print("=" * 70)
print("\n📋 This test will:")
print("   1. Import voice processor with UI")
print("   2. Create UI overlay (PIP mode)")
print("   3. Simulate voice interactions")
print("   4. Show UI updating in real-time")
print("\n⚠️ You should see:")
print("   - Small overlay window (bottom-right)")
print("   - Window stays on top of everything")
print("   - Draggable to reposition")
print("   - Animated pulsing orb")
print("\n")

input("Press ENTER to start test...")

try:
    from voice_processor import VoiceProcessor
    
    print("\n✅ Imported voice processor")
    print("🎨 Creating UI overlay...")
    
    # Create voice processor with UI enabled
    vp = VoiceProcessor(enable_ui=True)
    
    if vp.ui_ready:
        print("✅ UI overlay created - Check your screen!")
        print("   → Should see small window bottom-right")
        print("   → Try dragging it around!")
        print("\n📊 Simulating voice interactions...")
        
        # Simulate different states
        states = [
            ("Idle", lambda: vp.ui.set_idle(), 2),
            ("Active", lambda: vp.ui.set_active(), 2),
            ("Listening", lambda: vp.ui.set_listening(), 3),
            ("Processing 'Open Chrome'", lambda: vp.ui.set_processing("Open Chrome"), 2),
            ("Speaking response", lambda: vp.ui.set_speaking("Opening Chrome, sir."), 3),
            ("Listening again", lambda: vp.ui.set_listening(), 2),
            ("Processing 'Play music'", lambda: vp.ui.set_processing("Play music"), 2),
            ("Speaking response", lambda: vp.ui.set_speaking("Playing music, sir."), 3),
            ("Back to idle", lambda: vp.ui.set_idle(), 2),
        ]
        
        for state_name, action, duration in states:
            print(f"\n   State: {state_name}")
            action()
            vp.ui.update_ui()
            time.sleep(duration)
        
        print("\n✅ UI test complete!")
        print("\n💡 The UI overlay:")
        print("   ✅ Stays on top of all windows (PIP mode)")
        print("   ✅ Can be dragged to reposition")
        print("   ✅ Shows animated orb")
        print("   ✅ Updates with voice states")
        print("   ✅ Doesn't block other apps")
        print("\n🎯 Ready for full JARVIS integration!")
        print("\nClose the UI window to exit.")
        
        # Keep UI alive
        try:
            while vp.ui_ready:
                vp.ui.update_ui()
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\n👋 Test ended")
    else:
        print("❌ UI initialization failed")
        print("   Check if tkinter is installed")

except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
