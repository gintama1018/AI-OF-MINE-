"""
🎥 Desktop Mate Visual Demo - Perfect for Screen Recording!
Shows all actions clearly on screen with proper delays
"""

import sys
from pathlib import Path
import time
import pyautogui

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from services.automation.app_control import ApplicationController
from services.apps.app_writer import AppWriter

# Configure PyAutoGUI for visibility
pyautogui.PAUSE = 0.5  # Slower for recording

def countdown(seconds=3):
    """Countdown before starting"""
    for i in range(seconds, 0, -1):
        print(f"\n⏱️  Starting in {i}...")
        time.sleep(1)
    print("\n🎬 ACTION!\n")

def visual_demo_full():
    """
    Complete visual demo for screen recording
    """
    print("=" * 70)
    print("🎥 DESKTOP MATE - VISUAL DEMO (Screen Recording Ready)")
    print("=" * 70)
    print("\n📹 This demo is optimized for screen recording!")
    print("💡 All actions will be clearly visible\n")
    
    countdown(5)
    
    # Initialize
    print("📦 Step 0: Initializing services...")
    app_ctrl = ApplicationController()
    app_writer = AppWriter()
    time.sleep(2)
    
    # Demo 1: Open Chrome
    print("\n" + "=" * 70)
    print("🌐 DEMO 1: Opening Google Chrome")
    print("=" * 70)
    time.sleep(2)
    
    print("🚀 Launching Chrome...")
    app_ctrl.launch_by_name('chrome')
    print("✅ Chrome opened!")
    time.sleep(5)  # Let it load
    
    # Demo 2: Open Calculator
    print("\n" + "=" * 70)
    print("🔢 DEMO 2: Opening Calculator")
    print("=" * 70)
    time.sleep(2)
    
    print("🚀 Launching Calculator...")
    app_ctrl.launch_by_name('calculator')
    print("✅ Calculator opened!")
    time.sleep(3)
    
    # Demo 3: Volume Control
    print("\n" + "=" * 70)
    print("🔊 DEMO 3: Volume Control")
    print("=" * 70)
    time.sleep(2)
    
    print("📢 Increasing volume...")
    pyautogui.press('volumeup')
    time.sleep(0.5)
    pyautogui.press('volumeup')
    time.sleep(0.5)
    pyautogui.press('volumeup')
    print("✅ Volume increased!")
    time.sleep(2)
    
    print("📢 Decreasing volume...")
    pyautogui.press('volumedown')
    time.sleep(0.5)
    pyautogui.press('volumedown')
    time.sleep(0.5)
    pyautogui.press('volumedown')
    print("✅ Volume decreased!")
    time.sleep(2)
    
    # Demo 4: Start Menu + Notepad + Type
    print("\n" + "=" * 70)
    print("📝 DEMO 4: Notepad Automation (Main Feature!)")
    print("=" * 70)
    time.sleep(2)
    
    print("🎯 Step 1: Opening Start Menu...")
    pyautogui.press('win')
    time.sleep(2)  # Wait for Start menu animation
    
    print("⌨️  Step 2: Typing 'notepad'...")
    pyautogui.write('notepad', interval=0.15)
    time.sleep(2)
    
    print("↩️  Step 3: Pressing Enter...")
    pyautogui.press('enter')
    time.sleep(3)  # Wait for Notepad to fully open
    
    print("✍️  Step 4: Writing introduction...\n")
    
    introduction = """🤖 ANANYA - Your AI Desktop Mate

Hello! I am ANANYA, an advanced AI assistant living on your desktop!

✨ MY CAPABILITIES:

📱 Application Control:
   • Open apps (Chrome, Notepad, Calculator, VS Code)
   • Close apps
   • Manage windows

⚙️ System Control:
   • Volume control (up/down/mute)
   • Take screenshots
   • Lock PC
   • Shutdown/Restart/Sleep

🎵 Entertainment:
   • Play music on Spotify
   • YouTube automation

💬 Communication:
   • Send WhatsApp messages
   • Send emails (Gmail)

📁 File Management:
   • Search files
   • Organize files
   • Create/edit files

💻 Developer Tools:
   • Execute Python code
   • Open VS Code
   • Code generation

🤖 AI Features:
   • Natural language chat (Gemini 2.0)
   • Voice commands (coming soon)
   • Smart automation

🎨 Desktop Mate Features:
   • Cute animated character
   • Always on top
   • Draggable
   • Quick action menu (right-click)
   • Chat window (left-click)

---

This automation was performed by ANANYA!
Date: """ + time.strftime("%B %d, %Y at %I:%M %p")
    
    # Type with visible speed
    app_writer.type_text_slow(introduction, delay=0.02)
    
    print("\n✅ Introduction written!\n")
    time.sleep(3)
    
    # Demo 5: Screenshot
    print("\n" + "=" * 70)
    print("📸 DEMO 5: Taking Screenshot")
    print("=" * 70)
    time.sleep(2)
    
    print("📸 Pressing Print Screen...")
    pyautogui.press('printscreen')
    print("✅ Screenshot captured!")
    time.sleep(2)
    
    # Final message
    print("\n" + "=" * 70)
    print("🎉 DEMO COMPLETE!")
    print("=" * 70)
    print("\n✨ All features demonstrated successfully!")
    print("\n📹 Perfect for your screen recording! 🎥")
    print("\n💡 Running applications:")
    print("   • Chrome (opened)")
    print("   • Calculator (opened)")
    print("   • Notepad (with introduction written)")
    print("\n🎊 ANANYA Desktop Mate - Working perfectly!\n")

def quick_notepad_demo():
    """Quick demo - just Notepad with typing"""
    print("=" * 70)
    print("🎥 QUICK DEMO - Notepad Automation")
    print("=" * 70)
    
    countdown(3)
    
    app_writer = AppWriter()
    
    print("\n🎯 Opening Start Menu...")
    pyautogui.press('win')
    time.sleep(2)
    
    print("⌨️  Typing 'notepad'...")
    pyautogui.write('notepad', interval=0.2)
    time.sleep(2)
    
    print("🚀 Opening Notepad...")
    pyautogui.press('enter')
    time.sleep(3)
    
    print("✍️  Writing message...\n")
    
    message = """Hello! 👋

This is ANANYA - Your AI Desktop Mate!

I just automatically:
1. ✅ Opened Start Menu
2. ✅ Typed "notepad"
3. ✅ Launched Notepad
4. ✅ Started typing this message!

Pretty cool, right? 😎

I can do much more:
- Control apps
- Play music
- Send messages
- Execute code
- And so much more!

Created with ❤️ by your team!
"""
    
    app_writer.type_text_slow(message, delay=0.03)
    
    print("✅ Done!\n")
    time.sleep(2)

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║     🎥 ANANYA DESKTOP MATE - VISUAL DEMO (Recording Ready)    ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    
    print("📹 Choose demo for screen recording:\n")
    print("1. 🎬 FULL DEMO (5 minutes - All features)")
    print("   → Chrome, Calculator, Volume, Notepad, Screenshot")
    print()
    print("2. ⚡ QUICK DEMO (1 minute - Notepad only)")
    print("   → Start Menu → Notepad → Type message")
    print()
    
    choice = input("Enter choice (1 or 2): ").strip()
    
    print("\n" + "=" * 70)
    print("🎥 SCREEN RECORDING TIPS:")
    print("=" * 70)
    print("✅ Start your screen recording NOW")
    print("✅ Keep this terminal visible in one corner")
    print("✅ Let the rest of screen be visible for actions")
    print("✅ Demo will start in 5 seconds...")
    print("=" * 70)
    
    input("\nPress ENTER when recording is started... ")
    
    try:
        if choice == "1":
            visual_demo_full()
        elif choice == "2":
            quick_notepad_demo()
        else:
            print("❌ Invalid choice!")
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo stopped by user")
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()
