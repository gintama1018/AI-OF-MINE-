"""
🎬 JARVIS ULTIMATE DEMO - UI + Real Actions
The most impressive demo for social media
Shows UI overlay while JARVIS performs real computer tasks
"""

from jarvis_ui import JarvisUI
import pyautogui
import subprocess
import time
from pathlib import Path

def speak_jarvis_powershell(text):
    """Quick TTS without blocking"""
    safe_text = text.replace("'", "''")
    ps_command = f"""
    Add-Type -AssemblyName System.Speech
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $speak.Rate = 1
    $speak.Volume = 100
    $speak.Speak('{safe_text}')
    """
    subprocess.Popen(
        ['powershell', '-Command', ps_command],
        creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
    )

def ultimate_demo():
    """The ultimate JARVIS demo with UI + real actions"""
    
    print("\n🎬 JARVIS ULTIMATE DEMO - UI + Real Actions")
    print("=" * 70)
    print("\n🔥 THE MOST IMPRESSIVE DEMO!")
    print("\n💡 What happens:")
    print("   1. UI shows 'Listening' → Opens Notepad")
    print("   2. UI shows 'Processing' → Opens Calculator")
    print("   3. UI shows 'Speaking' → Opens Chrome")
    print("   4. Types search query automatically")
    print("\n⏱️ Duration: ~20 seconds")
    print("🎥 START YOUR SCREEN RECORDING NOW!")
    print("📱 Record in portrait OR landscape")
    print("\n💡 Pro tip: Position UI at bottom, apps in center")
    
    for i in range(5, 0, -1):
        print(f"\n   Starting in {i}...")
        time.sleep(1)
    
    print("\n🚀 DEMO STARTING!\n")
    
    # Create UI
    ui = JarvisUI()
    
    # Demo sequence with real actions
    actions = [
        # Start
        (1.0, "Idle", lambda: ui.set_idle(), None),
        
        # Action 1: Notepad
        (1.5, "Listening", lambda: ui.set_listening(), None),
        (0.5, "Processing", lambda: ui.set_processing("Open Notepad"), lambda: speak_jarvis_powershell("Opening Notepad, sir")),
        (0.5, "Execute", None, lambda: (
            pyautogui.press('win'),
            time.sleep(0.5),
            pyautogui.write('notepad', interval=0.08),
            time.sleep(0.3),
            pyautogui.press('enter')
        )),
        (1.5, "Speaking", lambda: ui.set_speaking("Opening Notepad, sir."), None),
        
        # Action 2: Calculator
        (1.5, "Listening", lambda: ui.set_listening(), None),
        (0.5, "Processing", lambda: ui.set_processing("Open Calculator"), lambda: speak_jarvis_powershell("Opening Calculator, sir")),
        (0.5, "Execute", None, lambda: (
            pyautogui.press('win'),
            time.sleep(0.5),
            pyautogui.write('calculator', interval=0.08),
            time.sleep(0.3),
            pyautogui.press('enter')
        )),
        (1.5, "Speaking", lambda: ui.set_speaking("Opening Calculator, sir."), None),
        
        # Action 3: Chrome + Search
        (1.5, "Listening", lambda: ui.set_listening(), None),
        (0.5, "Processing", lambda: ui.set_processing("Search for AI robots"), lambda: speak_jarvis_powershell("Searching for AI robots, sir")),
        (0.5, "Execute", None, lambda: (
            pyautogui.press('win'),
            time.sleep(0.5),
            pyautogui.write('chrome', interval=0.08),
            time.sleep(0.3),
            pyautogui.press('enter')
        )),
        (2.0, "Wait", None, None),  # Wait for Chrome to load
        (0.5, "Search", None, lambda: (
            pyautogui.hotkey('ctrl', 'l'),
            time.sleep(0.3),
            pyautogui.write('AI robots 2025', interval=0.05),
            pyautogui.press('enter')
        )),
        (2.0, "Speaking", lambda: ui.set_speaking("Searching for AI robots, sir."), None),
        
        # End
        (2.0, "Complete", lambda: ui.set_idle(), lambda: speak_jarvis_powershell("All tasks complete, sir")),
    ]
    
    state_index = [0]
    state_timer = [time.time()]
    
    def update():
        if state_index[0] < len(actions):
            duration, name, ui_action, exec_action = actions[state_index[0]]
            
            if time.time() - state_timer[0] >= duration:
                print(f"[{state_index[0]+1}/{len(actions)}] {name}")
                
                # Execute UI update
                if ui_action:
                    ui_action()
                
                # Execute real action
                if exec_action:
                    exec_action()
                
                state_index[0] += 1
                state_timer[0] = time.time()
        elif state_index[0] == len(actions):
            print("\n" + "=" * 70)
            print("  ✅ ULTIMATE DEMO COMPLETE!")
            print("=" * 70)
            print("\n🎯 What Just Happened:")
            print("   ✅ UI showed visual feedback")
            print("   ✅ JARVIS spoke each action")
            print("   ✅ Opened Notepad (no clicking!)")
            print("   ✅ Opened Calculator")
            print("   ✅ Opened Chrome and searched")
            print("\n🎬 STOP YOUR RECORDING NOW!")
            print("✂️ Edit, add music, post! 🚀\n")
            state_index[0] += 1
        
        ui.root.after(100, update)
    
    ui.root.after(100, update)
    ui.run()

if __name__ == "__main__":
    ultimate_demo()
