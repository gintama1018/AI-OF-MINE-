"""
🎬 JARVIS Self-Introduction Demo
Perfect for Instagram Reels!
- Speaks every action
- Opens apps via Start menu (looks human)
- Types introduction in Notepad
"""

import pyautogui
import pyttsx3
import time
from colorama import init, Fore, Style

init(autoreset=True)

def speak(text):
    """Speak and print text - creates new engine each time to prevent overlap"""
    print(f"{Fore.CYAN}🗣️ JARVIS: {Fore.WHITE}{text}")
    
    # Create fresh engine for each speech to prevent overlap
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed
    engine.setProperty('volume', 1.0)  # Volume
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.3)  # Small pause between speeches

def type_text(text, delay=0.05):
    """Type text character by character (realistic)"""
    for char in text:
        pyautogui.write(char, interval=delay)
        time.sleep(delay)

def open_app_via_start(app_name):
    """Open app using Start menu (looks human)"""
    speak(f"Opening {app_name}")
    
    # Click Start button
    pyautogui.press('win')
    time.sleep(0.5)
    
    # Type app name
    type_text(app_name, delay=0.08)
    time.sleep(0.8)
    
    # Press Enter to open
    pyautogui.press('enter')
    time.sleep(2)

def jarvis_intro_demo():
    """Main demo - JARVIS introduces itself"""
    
    print(f"{Fore.CYAN}{Style.BRIGHT}")
    print("=" * 60)
    print("  🤖 JARVIS Self-Introduction Demo")
    print("=" * 60)
    print(Style.RESET_ALL)
    
    # Introduction
    speak("Hello. I am JARVIS.")
    time.sleep(1)
    
    speak("Just A Rather Very Intelligent System.")
    time.sleep(1)
    
    speak("Let me introduce myself properly.")
    time.sleep(1.5)
    
    # Open Notepad via Start menu
    speak("I will open Notepad using the Start menu.")
    time.sleep(0.5)
    open_app_via_start("notepad")
    
    speak("Now I will type my introduction.")
    time.sleep(1.5)
    
    # Introduction text
    intro_text = """Hello! I am JARVIS
Just A Rather Very Intelligent System

I am an AI-powered voice assistant built with Python.

My Capabilities:
==================

1. Virtual Desktop Control
   - Create new desktops
   - Switch between desktops (like 3-finger swipe)
   - Manage multiple workspaces

2. Browser Automation
   - Open websites by voice
   - Control tabs (new, switch, close)
   - Search Google automatically

3. Application Management
   - Launch any application
   - Switch between windows
   - Close applications

4. System Control
   - Volume control
   - Take screenshots
   - System commands

5. AI Assistant
   - Powered by Google Gemini
   - Answer questions
   - Write code
   - Explain concepts

6. Voice Commands
   - Natural language understanding
   - Real-time response
   - Hands-free operation

Created with:
- Python
- Flask Backend
- Google Gemini AI
- PyAutoGUI
- Speech Recognition

I am here to make your life easier.
Just speak, and I will execute.

Welcome to the future of voice control!

- JARVIS
"""
    
    # Type introduction with realistic typing
    speak("Typing my introduction now.")
    time.sleep(1)
    
    for line in intro_text.split('\n'):
        type_text(line, delay=0.03)
        pyautogui.press('enter')
        time.sleep(0.05)
    
    time.sleep(1)
    speak("Introduction complete.")
    time.sleep(1)
    
    speak("This is JARVIS. I am ready to assist you.")
    time.sleep(0.5)
    
    print(f"\n{Fore.GREEN}✨ Demo Complete!")
    print(f"{Fore.YELLOW}Perfect for Instagram Reels! 🎬\n")

if __name__ == "__main__":
    print(f"\n{Fore.YELLOW}⚠️ Make sure:")
    print("1. Volume is on (JARVIS will speak)")
    print("2. Screen is visible (for recording)")
    print("3. No other windows blocking")
    print(f"\n{Fore.GREEN}Starting in 3 seconds...\n")
    
    time.sleep(3)
    
    try:
        jarvis_intro_demo()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Demo stopped by user.")
    except Exception as e:
        print(f"\n{Fore.RED}Error: {e}")
