"""
🎥 SUPER SIMPLE SCREEN RECORDING DEMO
Just shows visible actions - no complex imports
"""

import time
import pyautogui
import subprocess

def simple_demo():
    """Simple visual demo - guaranteed to work!"""
    
    print("\n" + "=" * 60)
    print("🎥 STARTING VISUAL DEMO IN 5 SECONDS...")
    print("=" * 60)
    print("\n📹 Make sure your screen recording is ON!")
    print("⚠️  Move this terminal to corner of screen\n")
    
    # Countdown
    for i in range(5, 0, -1):
        print(f"⏱️  Starting in {i}...")
        time.sleep(1)
    
    print("\n🎬 ACTION! Demo started...\n")
    time.sleep(1)
    
    # Demo 1: Open Chrome
    print("=" * 60)
    print("🌐 DEMO 1: Opening Chrome")
    print("=" * 60)
    time.sleep(2)
    
    print("🚀 Launching Chrome...")
    subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe"])
    time.sleep(4)
    print("✅ Chrome Opened!\n")
    time.sleep(2)
    
    # Demo 2: Open Calculator
    print("=" * 60)
    print("🔢 DEMO 2: Opening Calculator")
    print("=" * 60)
    time.sleep(2)
    
    print("🚀 Launching Calculator...")
    subprocess.Popen(["calc.exe"])
    time.sleep(3)
    print("✅ Calculator Opened!\n")
    time.sleep(2)
    
    # Demo 3: Open Notepad with automation
    print("=" * 60)
    print("📝 DEMO 3: Notepad Automation (MAIN DEMO)")
    print("=" * 60)
    time.sleep(2)
    
    print("🎯 Step 1: Opening Start Menu...")
    pyautogui.press('win')
    time.sleep(2)
    
    print("⌨️  Step 2: Typing 'notepad'...")
    for char in "notepad":
        pyautogui.write(char)
        time.sleep(0.2)
    time.sleep(2)
    
    print("↩️  Step 3: Pressing Enter...")
    pyautogui.press('enter')
    time.sleep(3)
    
    print("✍️  Step 4: Writing message...\n")
    time.sleep(1)
    
    # Type message character by character (VISIBLE!)
    message = """Hello! I am ANANYA - Your AI Desktop Mate! 🤖

Watch this! I just automatically:

✅ Opened Start Menu
✅ Typed "notepad"  
✅ Launched Notepad
✅ And now I'm typing this message!

I can also:
🌐 Open Chrome
🔢 Open Calculator
🎵 Play Music
💬 Send WhatsApp Messages
📁 Search Files
💻 Execute Code
⚙️ Control Your System

Pretty cool, right? 😎

This is AI automation in action!

Created by: ANANYA Desktop Mate
Date: """ + time.strftime("%B %d, %Y")
    
    for char in message:
        pyautogui.write(char, interval=0.01)
        if char in ['.', '!', '\n']:
            time.sleep(0.1)  # Pause at punctuation
    
    print("✅ Message Written!\n")
    time.sleep(3)
    
    # Demo 4: Volume Control (VISIBLE!)
    print("=" * 60)
    print("🔊 DEMO 4: Volume Control")
    print("=" * 60)
    time.sleep(2)
    
    print("📢 Volume UP...")
    for i in range(3):
        pyautogui.press('volumeup')
        time.sleep(0.8)
    print("✅ Volume Increased!\n")
    time.sleep(2)
    
    print("📢 Volume DOWN...")
    for i in range(3):
        pyautogui.press('volumedown')
        time.sleep(0.8)
    print("✅ Volume Decreased!\n")
    time.sleep(2)
    
    # DONE!
    print("=" * 60)
    print("🎉 DEMO COMPLETE!")
    print("=" * 60)
    print("\n✨ Successfully demonstrated:")
    print("   ✅ Chrome opened")
    print("   ✅ Calculator opened")
    print("   ✅ Notepad opened and typed message")
    print("   ✅ Volume controlled")
    print("\n🎥 Stop your screen recording now!")
    print("\n🎊 ANANYA Desktop Mate - Working Perfectly!\n")

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     🎥 ANANYA - SCREEN RECORDING DEMO 🎥        ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    print("📹 INSTRUCTIONS:")
    print("1. Move this terminal to CORNER of screen (small size)")
    print("2. START your screen recording software")
    print("3. Make sure desktop/apps are visible on screen")
    print("4. Press ENTER to begin demo\n")
    
    input("Press ENTER when ready to start recording demo... ")
    
    try:
        simple_demo()
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
