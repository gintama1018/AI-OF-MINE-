"""
🎯 JARVIS UI - ULTIMATE SELECTOR
Choose between 3 reactor styles!
"""

print("⚡ JARVIS ARC REACTOR - ULTIMATE SELECTOR")
print("=" * 70)
print("\n🎨 Choose your reactor experience:\n")

print("1️⃣  PyQt6 - PROFESSIONAL (GPU-Accelerated)")
print("     ✨ TRUE transparency & blur effects")
print("     ⚡ Smooth 60 FPS animations")
print("     🎨 Glass-effect HUD panels")
print("     💎 Modern, cinematic look")
print("     → Best for: Instagram, demos, wow factor")
print()

print("2️⃣  Tkinter PIP - COMPACT & CLEAN")
print("     🎯 600x600 window (movable)")
print("     🔄 3 rotating rings (52 segments)")
print("     💪 Bold, aesthetic design")
print("     📱 Less resource usage")
print("     → Best for: Daily use, multitasking")
print()

print("3️⃣  Tkinter Fullscreen - WEB-STYLE")
print("     🌟 100 animated particles")
print("     📊 4 draggable panels")
print("     ⏰ Live stats & time")
print("     🎬 Fullscreen experience")
print("     → Best for: Presentations, big screen")
print()

choice = input("Enter 1, 2, or 3: ").strip()

if choice == "1":
    print("\n🚀 Loading PyQt6 PROFESSIONAL reactor...")
    print("   GPU-accelerated with glass effects!\n")
    
    import sys
    from PyQt6.QtWidgets import QApplication
    from jarvis_ui_pyqt6 import JarvisUIQt
    
    app = QApplication(sys.argv)
    ui = JarvisUIQt()
    
    def on_click():
        print("🎤 MIC ACTIVATED!")
    
    ui.set_click_callback(on_click)
    
    print("✅ Professional reactor online!\n")
    sys.exit(app.exec())

elif choice == "2":
    print("\n🎯 Loading Tkinter PIP reactor...")
    print("   Compact & clean design!\n")
    
    from jarvis_ui import JarvisUI
    import time
    
    ui = JarvisUI()
    
    def on_click():
        print("🎤 MIC ACTIVATED!")
        ui.set_listening()
    
    ui.set_click_callback(on_click)
    
    print("✅ PIP reactor online!\n")
    
    try:
        while True:
            ui.update_ui()
            time.sleep(0.033)
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
        ui.close()

elif choice == "3":
    print("\n🌟 Loading Tkinter WEB-STYLE reactor...")
    print("   Fullscreen with particles!\n")
    
    from jarvis_ui_web_style import JarvisUIWebStyle
    
    ui = JarvisUIWebStyle()
    ui.root.bind('<Escape>', lambda e: ui.close())
    
    def on_click():
        print("🎤 MIC ACTIVATED!")
    
    ui.set_click_callback(on_click)
    
    print("✅ Web-style reactor online!\n")
    ui.run()

else:
    print("\n❌ Invalid choice. Run again and enter 1, 2, or 3.")
    print("\n💡 TIP: Press 1 for the most impressive PyQt6 version!")
