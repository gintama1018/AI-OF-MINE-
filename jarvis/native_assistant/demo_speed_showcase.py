"""
🎬 JARVIS Speed Demo - Automated Showcase
30-second rapid-fire demo for Instagram/Social Media
Shows off: Window Manager, Browser Control, Speed, Context Awareness
"""

import time
import pyautogui
import subprocess
import os
from pathlib import Path
import threading

# Speed settings
COMMAND_DELAY = 2.5  # Seconds between commands (adjust for pacing)
TYPING_SPEED = 0.08  # Character typing interval

# TTS lock for non-overlapping speech
tts_lock = threading.Lock()

def speak(text):
    """Speak text using PowerShell TTS (non-blocking)"""
    def _speak():
        with tts_lock:
            try:
                ps_command = f'''
                Add-Type -AssemblyName System.Speech
                $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
                $synth.Rate = 1
                $synth.Volume = 100
                $synth.Speak("{text}")
                '''
                subprocess.run(['powershell', '-Command', ps_command], 
                             capture_output=True, timeout=10)
            except Exception as e:
                print(f"⚠️ TTS error: {e}")
    
    # Run in thread to avoid blocking
    thread = threading.Thread(target=_speak)
    thread.daemon = True
    thread.start()
    
    # Small delay to let speech start
    time.sleep(0.3)

def speak_command(text):
    """Display and speak what command is being executed"""
    print(f"\n{'='*60}")
    print(f"🎤 JARVIS: {text}")
    print(f"{'='*60}")
    
    # Speak the command
    speak(text)

def demo_intro():
    """Show intro message"""
    print("\n" + "="*60)
    print("  🎬 JARVIS SPEED DEMO - AUTOMATED SHOWCASE")
    print("="*60)
    print("\n📋 Demo Flow:")
    print("   1. Open Calculator")
    print("   2. Open Notepad") 
    print("   3. Open Notepad again (shows window switching!)")
    print("   4. Open Chrome")
    print("   5. Search for 'AI robots'")
    print("   6. Zoom in")
    print("   7. Zoom out")
    print("   8. Open File Explorer")
    print("   9. Go to Downloads")
    print("   10. Play music on YouTube")
    print("\n⏱️ Total time: ~30 seconds")
    print("🎥 START YOUR SCREEN RECORDING NOW!")
    print("🔊 JARVIS WILL SPEAK EACH COMMAND!")
    print("\nStarting in 5 seconds...")
    
    for i in range(5, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    print("\n🚀 DEMO STARTING!\n")
    
    # Intro greeting
    speak("Demo starting, sir. Watch me control your computer.")

def open_app_via_start(app_name, wait_time=1.5):
    """Open app via Start menu (keyboard only)"""
    speak_command(f"Opening {app_name}, sir")
    
    # Press Win key
    pyautogui.press('win')
    time.sleep(0.6)
    
    # Type app name
    pyautogui.write(app_name, interval=TYPING_SPEED)
    time.sleep(0.4)
    
    # Press Enter
    pyautogui.press('enter')
    time.sleep(wait_time)
    
    print(f"✅ {app_name} opened")

def search_in_browser(query):
    """Search in Chrome browser"""
    speak_command(f"Searching for {query}, sir")
    
    # Focus address bar
    pyautogui.hotkey('ctrl', 'l')
    time.sleep(0.3)
    
    # Type query
    pyautogui.write(query, interval=TYPING_SPEED)
    time.sleep(0.3)
    
    # Press Enter
    pyautogui.press('enter')
    time.sleep(1.5)
    
    print(f"✅ Searched for: {query}")

def zoom_in_browser():
    """Zoom in (Ctrl+=)"""
    speak_command("Zooming in, sir")
    
    pyautogui.keyDown('ctrl')
    pyautogui.press('=')
    pyautogui.keyUp('ctrl')
    time.sleep(0.5)
    
    print("✅ Zoomed in")

def zoom_out_browser():
    """Zoom out (Ctrl+-)"""
    speak_command("Zooming out, sir")
    
    pyautogui.keyDown('ctrl')
    pyautogui.press('-')
    pyautogui.keyUp('ctrl')
    time.sleep(0.5)
    
    print("✅ Zoomed out")

def open_file_explorer():
    """Open File Explorer (Win+E)"""
    speak_command("Opening File Explorer, sir")
    
    pyautogui.hotkey('win', 'e')
    time.sleep(1.0)
    
    print("✅ File Explorer opened")

def navigate_to_downloads():
    """Navigate to Downloads in Explorer"""
    speak_command("Navigating to Downloads, sir")
    
    # Focus address bar
    pyautogui.hotkey('alt', 'd')
    time.sleep(0.3)
    
    # Type Downloads path
    downloads_path = str(Path.home() / 'Downloads')
    pyautogui.write(downloads_path, interval=0.03)
    time.sleep(0.3)
    
    # Press Enter
    pyautogui.press('enter')
    time.sleep(1.0)
    
    print("✅ Navigated to Downloads")

def open_youtube_music(query):
    """Open YouTube with music search"""
    speak_command(f"Playing {query} on YouTube, sir")
    
    # Build YouTube URL
    search_query = query.replace(' ', '+')
    url = f"https://www.youtube.com/results?search_query={search_query}"
    
    # Open in default browser
    subprocess.run(['start', url], shell=True)
    time.sleep(2.0)
    
    print(f"✅ YouTube opened: {query}")

def switch_to_existing_app(app_name):
    """Try to switch to existing app (Alt+Tab simulation)"""
    speak_command(f"Switching to {app_name}, sir")
    
    # This demonstrates that second "open" brings window to front
    # In real JARVIS, Window Manager handles this
    pyautogui.press('win')
    time.sleep(0.6)
    pyautogui.write(app_name, interval=TYPING_SPEED)
    time.sleep(0.4)
    pyautogui.press('enter')
    time.sleep(1.0)
    
    print(f"✅ Switched to {app_name}")

def run_speed_demo():
    """Run the complete speed demo"""
    
    # Show intro
    demo_intro()
    
    # === DEMO SEQUENCE ===
    
    # 1. Open Calculator
    open_app_via_start("calculator")
    time.sleep(COMMAND_DELAY)
    
    # 2. Open Notepad
    open_app_via_start("notepad")
    time.sleep(COMMAND_DELAY)
    
    # 3. Open Notepad AGAIN (shows window switching!)
    switch_to_existing_app("notepad")
    time.sleep(COMMAND_DELAY)
    
    # 4. Open Chrome
    open_app_via_start("chrome", wait_time=2.0)
    time.sleep(COMMAND_DELAY)
    
    # 5. Search in Chrome
    search_in_browser("AI robots")
    time.sleep(COMMAND_DELAY)
    
    # 6. Zoom in
    zoom_in_browser()
    time.sleep(COMMAND_DELAY)
    
    # 7. Zoom out
    zoom_out_browser()
    time.sleep(COMMAND_DELAY)
    
    # 8. Open File Explorer
    open_file_explorer()
    time.sleep(COMMAND_DELAY)
    
    # 9. Navigate to Downloads
    navigate_to_downloads()
    time.sleep(COMMAND_DELAY)
    
    # 10. Play music on YouTube
    open_youtube_music("Eminem Lose Yourself")
    time.sleep(2.0)
    
    # === DEMO COMPLETE ===
    
    speak("Demo complete, sir. All systems operational.")
    
    print("\n" + "="*60)
    print("  ✅ DEMO COMPLETE!")
    print("="*60)
    print("\n📹 Stop your recording now!")
    print("🎬 Edit and post to Instagram/TikTok")
    print("\n💡 Pro Tips for Editing:")
    print("   - Speed up to 1.25x for faster pacing")
    print("   - Add text overlays showing each command")
    print("   - Add background music")
    print("   - Use transitions between commands")
    print("   - Add slow-mo on impressive parts (window switching)")
    print("\n🔥 Suggested Caption:")
    print("   'I built an AI that controls my PC faster than I can type 🤖'")
    print("   'Voice commands only. No clicking. No typing.'")
    print("   'Full code coming soon 👀'")
    print("\n")

if __name__ == "__main__":
    print("\n🎥 JARVIS SPEED DEMO - AUTOMATED SHOWCASE")
    print("=" * 60)
    print("\n⚠️ IMPORTANT:")
    print("   1. Close all apps before starting")
    print("   2. Start your screen recorder (Win+G)")
    print("   3. Make sure audio is recording")
    print("   4. Position windows for best view")
    print("\n📊 Settings:")
    print(f"   - Command delay: {COMMAND_DELAY}s")
    print(f"   - Typing speed: {TYPING_SPEED}s per char")
    print(f"   - Total duration: ~30-40 seconds")
    
    input("\n✅ Press ENTER when ready to start demo...")
    
    # Run the demo
    run_speed_demo()
