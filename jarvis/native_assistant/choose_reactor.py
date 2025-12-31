"""
🎯 CHOOSE YOUR REACTOR STYLE
Quick demo to test both UI styles
"""

import sys

print("⚡ JARVIS ARC REACTOR - STYLE SELECTOR")
print("=" * 60)
print("\n🎨 Choose your reactor style:\n")
print("1️⃣  WEB-STYLE (Fullscreen, cinematic, particles, 4 panels)")
print("     → Best for: Demos, recordings, Instagram")
print("     → Features: 100 particles, live stats, draggable panels")
print()
print("2️⃣  ORIGINAL (PIP mode, minimal, clean, compact)")
print("     → Best for: Daily use, multitasking")
print("     → Features: 600x600 window, bold design, minimal HUD")
print()

choice = input("Enter 1 or 2: ").strip()

if choice == "1":
    print("\n🌟 Loading WEB-STYLE reactor...")
    print("\n📋 CONTROLS:")
    print("   - SINGLE CLICK reactor = Activate mic")
    print("   - DOUBLE CLICK reactor = Toggle HUD panels")
    print("   - DRAG panels = Reposition")
    print("   - ESC = Exit\n")
    
    from jarvis_ui_web_style import JarvisUIWebStyle
    
    ui = JarvisUIWebStyle()
    ui.root.bind('<Escape>', lambda e: ui.close())
    
    def on_click():
        print("🎤 MIC ACTIVATED!")
    
    ui.set_click_callback(on_click)
    
    print("✅ Ready! Click the reactor!\n")
    ui.run()

elif choice == "2":
    print("\n🎯 Loading ORIGINAL reactor...")
    print("\n📋 CONTROLS:")
    print("   - SINGLE CLICK reactor = Activate mic")
    print("   - DOUBLE CLICK reactor = Toggle widgets")
    print("   - DRAG = Move window\n")
    
    from jarvis_ui import JarvisUI
    
    ui = JarvisUI()
    
    def on_click():
        print("🎤 MIC ACTIVATED!")
        ui.set_listening()
    
    ui.set_click_callback(on_click)
    
    print("✅ Ready! Click the reactor!\n")
    
    import time
    try:
        while True:
            ui.update_ui()
            time.sleep(0.033)
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
        ui.close()

else:
    print("\n❌ Invalid choice. Run again and enter 1 or 2.")
