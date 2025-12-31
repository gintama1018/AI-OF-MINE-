"""
🎬 JARVIS UI - Quick Video Demo
Perfect for Instagram Reels/TikTok
Shows off the animated UI in 15 seconds
"""

from jarvis_ui import JarvisUI
import time

def quick_demo():
    """15-second UI showcase"""
    print("\n🎬 JARVIS UI - 15 Second Showcase")
    print("=" * 60)
    print("\n💡 This will show:")
    print("   1. Animated pulsing orb")
    print("   2. All UI states (Idle → Listening → Speaking)")
    print("   3. Real-time status updates")
    print("\n🎥 PERFECT FOR RECORDING!")
    print("\n⏱️ Duration: 15 seconds")
    print("📱 Record in portrait mode for Reels/TikTok")
    
    input("\n✅ Press ENTER to start 15-second demo...")
    
    ui = JarvisUI()
    
    # Quick state sequence (15 seconds total)
    states = [
        (1.0, lambda: ui.set_idle()),
        (2.0, lambda: ui.set_active()),
        (2.0, lambda: ui.set_listening()),
        (2.0, lambda: ui.set_processing("Open Chrome")),
        (2.5, lambda: ui.set_speaking("Opening Chrome, sir.")),
        (2.0, lambda: ui.set_listening()),
        (1.5, lambda: ui.set_processing("Play music")),
        (2.0, lambda: ui.set_speaking("Playing your favorite music, sir.")),
    ]
    
    state_index = [0]
    state_timer = [time.time()]
    
    def update():
        if state_index[0] < len(states):
            duration, action = states[state_index[0]]
            if time.time() - state_timer[0] >= duration:
                action()
                state_index[0] += 1
                state_timer[0] = time.time()
        
        ui.root.after(100, update)
    
    ui.root.after(100, update)
    ui.run()

if __name__ == "__main__":
    quick_demo()
