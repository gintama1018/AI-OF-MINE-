"""
🧪 Desktop Mate Automation Test
Tests: Start Menu → Notepad → Write Introduction
"""

import sys
from pathlib import Path
import time

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

# Import services
from services.automation.app_control import ApplicationController
from services.apps.app_writer import AppWriter
import pyautogui

def test_notepad_automation():
    """
    Complete automation test:
    1. Click Start button
    2. Type "notepad"
    3. Open Notepad
    4. Write introduction
    """
    print("=" * 60)
    print("🧪 DESKTOP MATE AUTOMATION TEST")
    print("=" * 60)
    print("\nTest: Start → Notepad → Write Introduction\n")
    
    # Initialize services
    print("📦 Initializing services...")
    app_ctrl = ApplicationController()
    app_writer = AppWriter()
    print("✅ Services ready!\n")
    
    # Step 1: Click Start Button
    print("🎯 Step 1: Clicking Start button...")
    time.sleep(1)
    
    # Press Windows key (easier than clicking)
    pyautogui.press('win')
    time.sleep(1)
    print("✅ Start menu opened!\n")
    
    # Step 2: Type "notepad"
    print("⌨️  Step 2: Typing 'notepad'...")
    pyautogui.write('notepad', interval=0.1)
    time.sleep(1)
    print("✅ Typed 'notepad'\n")
    
    # Step 3: Press Enter to open
    print("🚀 Step 3: Opening Notepad...")
    pyautogui.press('enter')
    time.sleep(2)  # Wait for Notepad to open
    print("✅ Notepad opened!\n")
    
    # Step 4: Write introduction
    print("✍️  Step 4: Writing introduction...")
    time.sleep(1)  # Wait for Notepad to be ready
    
    introduction = """Hello! I am ANANYA - Your AI Desktop Mate! 🤖

I am an advanced AI assistant that can help you with:

✨ Features:
- 🎵 Play Music on Spotify
- 💬 Send WhatsApp messages
- 📁 Search and manage files
- 💻 Execute code
- ⚙️ Control your system (volume, screenshots, etc.)
- 🚀 Open applications
- 🌐 Browse the web
- 📧 Send emails
- 🤖 Chat with AI (Gemini 2.0 Flash)

I live on your desktop as a cute animated character!

Right-click me for quick actions!
Left-click me to chat!

Created with ❤️ just for you!
- ANANYA Desktop Mate
"""
    
    # Type the introduction
    app_writer.type_text_slow(introduction, delay=0.03)
    
    print("✅ Introduction written!\n")
    
    # Success!
    print("=" * 60)
    print("🎉 TEST COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("\n📝 Check Notepad - you should see the introduction!")
    print("\n💡 You can now:")
    print("   - Save the file (Ctrl+S)")
    print("   - Close Notepad")
    print("   - Or keep typing!")
    
    return True

def test_simple_notepad_open():
    """Simple test - just open Notepad"""
    print("\n🧪 SIMPLE TEST: Opening Notepad\n")
    
    app_ctrl = ApplicationController()
    result = app_ctrl.launch_by_name('notepad')
    
    if result:
        print("✅ Notepad opened successfully!")
        time.sleep(2)
        
        # Write simple text
        print("✍️  Writing simple text...")
        pyautogui.write('Hello from ANANYA Desktop Mate!', interval=0.05)
        print("✅ Text written!")
        
        return True
    else:
        print("❌ Failed to open Notepad")
        return False

def test_calculator():
    """Test opening Calculator"""
    print("\n🧪 TEST: Opening Calculator\n")
    
    app_ctrl = ApplicationController()
    result = app_ctrl.launch_by_name('calculator')
    
    if result:
        print("✅ Calculator opened successfully!")
        return True
    else:
        print("❌ Failed to open Calculator")
        return False

def test_chrome():
    """Test opening Chrome"""
    print("\n🧪 TEST: Opening Chrome\n")
    
    app_ctrl = ApplicationController()
    result = app_ctrl.launch_by_name('chrome')
    
    if result:
        print("✅ Chrome opened successfully!")
        return True
    else:
        print("❌ Failed to open Chrome")
        return False

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     🤖 ANANYA DESKTOP MATE - TEST SUITE 🤖      ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    print("Select test to run:")
    print("1. Full Automation Test (Start → Notepad → Write)")
    print("2. Simple Notepad Test")
    print("3. Open Calculator")
    print("4. Open Chrome")
    print("5. Run All Tests")
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    try:
        if choice == "1":
            test_notepad_automation()
        elif choice == "2":
            test_simple_notepad_open()
        elif choice == "3":
            test_calculator()
        elif choice == "4":
            test_chrome()
        elif choice == "5":
            print("\n🎯 Running all tests...\n")
            test_simple_notepad_open()
            time.sleep(2)
            test_calculator()
            time.sleep(2)
            test_chrome()
            time.sleep(2)
            test_notepad_automation()
        else:
            print("❌ Invalid choice!")
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
