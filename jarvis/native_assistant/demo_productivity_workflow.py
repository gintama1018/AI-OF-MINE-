"""
🎬 JARVIS Productivity Workflow Demo - VIRAL SHOWCASE
"Watch AI handle my entire morning routine in 30 seconds"

Showcases:
- Multi-app coordination
- Real browser automation
- File management
- Music for focus
- Natural conversation flow

Hook: "My AI assistant does my entire morning routine while I drink coffee ☕"
"""

import time
import pyautogui
import subprocess
import os
from pathlib import Path
import threading

# Speed settings
ACTION_DELAY = 3.0  # Seconds between major actions
MINI_DELAY = 1.5    # Seconds between quick actions
TYPING_SPEED = 0.05

def speak_jarvis(text, wait=True):
    """JARVIS speaks with voice"""
    print(f"\n🎤 JARVIS: '{text}'")
    print("="*70)
    
    safe_text = text.replace("'", "''")
    ps_command = f"""
    Add-Type -AssemblyName System.Speech
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $speak.Rate = 1
    $speak.Volume = 100
    $speak.Speak('{safe_text}')
    """
    
    if wait:
        subprocess.run(
            ['powershell', '-Command', ps_command],
            capture_output=True,
            timeout=10,
            creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
        )
    else:
        # Non-blocking
        subprocess.Popen(
            ['powershell', '-Command', ps_command],
            creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
        )

def demo_intro():
    """Show dramatic intro"""
    print("\n" + "="*70)
    print("  🎬 JARVIS PRODUCTIVITY WORKFLOW DEMO")
    print("  'My AI does my morning routine while I drink coffee ☕'")
    print("="*70)
    print("\n📋 THE WORKFLOW:")
    print("   1. ✅ Check today's tasks (Notepad)")
    print("   2. 📧 Open email for quick check")
    print("   3. 🌐 Research: Open articles on AI trends")
    print("   4. 📁 Organize: Go to Downloads, create 'Today' folder")
    print("   5. 🎵 Play focus music (YouTube)")
    print("   6. 💻 Open VS Code for coding")
    print("   7. ✨ Ready to work!")
    print("\n⏱️ Total time: ~35 seconds")
    print("🎥 START YOUR SCREEN RECORDING NOW!")
    print("\n💡 Caption idea:")
    print('   "While you manually click 50 times, my AI does it in 30 seconds 🤖"')
    print('   "#AI #Productivity #Automation #JARVIS #Python"')
    
    for i in range(5, 0, -1):
        print(f"\n   Starting in {i}...")
        time.sleep(1)
    
    print("\n🚀 DEMO STARTING!\n")
    time.sleep(1)

def open_app_quick(app_name, wait_time=1.5):
    """Open app via Start menu"""
    speak_jarvis(f"Opening {app_name}, sir.")
    pyautogui.press('win')
    time.sleep(0.5)
    pyautogui.write(app_name, interval=0.08)
    time.sleep(0.3)
    pyautogui.press('enter')
    time.sleep(wait_time)

def search_and_open_web(query, say_text=None):
    """Search in Chrome"""
    if say_text:
        speak_jarvis(say_text)
    else:
        speak_jarvis(f"Searching for {query}, sir.")
    
    # Focus Chrome (assuming it's open)
    pyautogui.hotkey('ctrl', 'l')
    time.sleep(0.3)
    pyautogui.write(query, interval=0.05)
    pyautogui.press('enter')
    time.sleep(2.0)

def create_folder_in_downloads(folder_name):
    """Navigate to Downloads and create folder"""
    speak_jarvis(f"Creating folder {folder_name} in Downloads, sir.")
    
    # Open File Explorer
    pyautogui.hotkey('win', 'e')
    time.sleep(1.0)
    
    # Navigate to Downloads via address bar
    pyautogui.hotkey('alt', 'd')
    time.sleep(0.3)
    downloads_path = str(Path.home() / 'Downloads')
    pyautogui.write(downloads_path, interval=0.03)
    pyautogui.press('enter')
    time.sleep(1.0)
    
    # Create new folder
    pyautogui.hotkey('ctrl', 'shift', 'n')
    time.sleep(0.5)
    pyautogui.write(folder_name, interval=0.08)
    pyautogui.press('enter')
    time.sleep(1.0)

def play_youtube_music(query):
    """Open YouTube with music"""
    speak_jarvis("Playing focus music, sir.")
    search_query = query.replace(' ', '+')
    url = f"https://www.youtube.com/results?search_query={search_query}"
    subprocess.run(['start', url], shell=True)
    time.sleep(2.5)

def run_productivity_demo():
    """Run the complete productivity workflow"""
    
    demo_intro()
    
    # ============================================================
    # ACT 1: MORNING CHECK-IN
    # ============================================================
    
    speak_jarvis("Good morning, sir. Setting up your workspace.")
    time.sleep(1.5)
    
    # 1. Open Notepad for tasks
    open_app_quick("notepad", wait_time=1.5)
    time.sleep(0.5)
    
    # Type a quick task
    pyautogui.write("Today's Priority: Build JARVIS demo", interval=0.05)
    time.sleep(MINI_DELAY)
    
    # 2. Open Chrome for email check
    speak_jarvis("Opening your browser, sir.")
    open_app_quick("chrome", wait_time=2.0)
    time.sleep(ACTION_DELAY)
    
    # ============================================================
    # ACT 2: RESEARCH MODE
    # ============================================================
    
    # 3. Research AI trends
    search_and_open_web("latest AI trends 2025", say_text="Researching AI trends, sir.")
    time.sleep(ACTION_DELAY)
    
    # Open new tab for more research
    speak_jarvis("Opening another research tab, sir.")
    pyautogui.hotkey('ctrl', 't')
    time.sleep(0.5)
    search_and_open_web("Python automation tutorials", say_text=None)
    time.sleep(ACTION_DELAY)
    
    # ============================================================
    # ACT 3: FILE ORGANIZATION
    # ============================================================
    
    # 4. Create folder in Downloads
    create_folder_in_downloads("Work_Today")
    time.sleep(ACTION_DELAY)
    
    # ============================================================
    # ACT 4: FOCUS MODE
    # ============================================================
    
    # 5. Play focus music
    play_youtube_music("lofi hip hop study beats")
    time.sleep(ACTION_DELAY)
    
    # ============================================================
    # ACT 5: READY TO WORK
    # ============================================================
    
    # 6. Open VS Code
    speak_jarvis("Opening Visual Studio Code, sir.")
    open_app_quick("code", wait_time=2.0)
    time.sleep(ACTION_DELAY)
    
    # ============================================================
    # FINALE
    # ============================================================
    
    speak_jarvis("Your workspace is ready, sir. All systems operational.")
    time.sleep(1.5)
    
    print("\n" + "="*70)
    print("  ✅ PRODUCTIVITY WORKFLOW COMPLETE!")
    print("="*70)
    print("\n🎯 What Just Happened:")
    print("   ✅ Opened task list (Notepad)")
    print("   ✅ Launched browser")
    print("   ✅ Researched AI trends (2 tabs)")
    print("   ✅ Organized files (new folder)")
    print("   ✅ Started focus music (YouTube)")
    print("   ✅ Opened coding environment (VS Code)")
    print("\n⏱️ Time: ~35 seconds")
    print("💪 Equivalent manual clicks: 50+")
    print("\n🎬 EDITING TIPS:")
    print("   - Add text overlays for each step")
    print("   - Speed up boring parts (1.5x)")
    print("   - Slow-mo on impressive moments")
    print("   - Add upbeat background music")
    print("   - Show your coffee cup in corner (hands-free vibe)")
    print("\n🔥 VIRAL HOOKS:")
    print('   "POV: Your AI does your morning routine"')
    print('   "Stop clicking, start commanding"')
    print('   "This is why I\'m never going back to manual work"')
    print('   "My productivity stack: Coffee + AI"')
    print("\n📱 HASHTAGS:")
    print("   #AI #Productivity #Automation #TechTok #Programming")
    print("   #JARVIS #Python #Developer #WorkSmart #FutureTech")
    print("\n")

if __name__ == "__main__":
    print("\n🎥 JARVIS PRODUCTIVITY WORKFLOW - VIRAL SHOWCASE")
    print("="*70)
    print("\n⚠️ BEFORE YOU START:")
    print("   1. ✅ Close all apps (clean slate)")
    print("   2. 🎥 Start screen recorder (Win+G)")
    print("   3. 🎤 Make sure audio recording is ON")
    print("   4. ☕ Get your coffee ready (for the aesthetic)")
    print("   5. 📱 Have your phone visible recording screen (meta content)")
    print("\n💡 PRO TIP:")
    print("   Record in portrait mode OR crop to 9:16 for Reels/TikTok")
    print("\n📊 Demo Stats:")
    print(f"   - Actions: 7 major steps")
    print(f"   - Duration: ~35 seconds")
    print(f"   - Apps: Notepad, Chrome, Explorer, YouTube, VS Code")
    print(f"   - Voice: JARVIS speaks each action")
    
    input("\n✅ Press ENTER when ready to start demo...")
    
    # Run the demo
    run_productivity_demo()
