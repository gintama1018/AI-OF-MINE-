"""
Test Visual Human-Like Automation
Shows how JARVIS opens apps and types like a human
"""
import pyautogui
import time

print("="*60)
print("  JARVIS VISUAL AUTOMATION TEST")
print("="*60)
print("\nThis demonstrates how JARVIS controls your PC like a human!")
print("\nTest 1: Opening Notepad (like a human)")
print("  - Move mouse to Start button")
print("  - Click Start")
print("  - Type 'notepad'")
print("  - Press Enter")
print("\nStarting in 3 seconds... WATCH YOUR SCREEN!")
time.sleep(3)

# Set visible speed
pyautogui.PAUSE = 0.3

# Step 1: Move to Start button
print("\n🖱️ Moving mouse to Start button...")
screen_width, screen_height = pyautogui.size()
pyautogui.moveTo(20, screen_height - 20, duration=0.5)
time.sleep(0.2)

# Step 2: Click Start
print("🖱️ Clicking Start button...")
pyautogui.click()
time.sleep(0.8)

# Step 3: Type 'notepad'
print("⌨️ Typing 'notepad' in search...")
pyautogui.write('notepad', interval=0.1)
time.sleep(0.5)

# Step 4: Press Enter
print("⌨️ Pressing Enter...")
pyautogui.press('enter')

print("\n✅ Notepad should be opening now!")
print("\nWait for Notepad to open, then running Test 2...")
time.sleep(3)

# Test 2: Type code into Notepad
print("\n" + "="*60)
print("Test 2: Writing Python code (like a human)")
print("  - Move mouse to Notepad window")
print("  - Click to focus")
print("  - Type code with visible delay")
print("="*60)
time.sleep(2)

# Move to center and click
print("\n🖱️ Clicking on Notepad window...")
pyautogui.moveTo(screen_width // 2, screen_height // 2, duration=0.5)
time.sleep(0.2)
pyautogui.click()
time.sleep(0.3)

# Type code
print("⌨️ Typing Python code...")
code = 'print("Hello, World!")'
pyautogui.write(code, interval=0.15)

print("\n✅ Code typed! Watch the text appear character by character!")
print("\n" + "="*60)
print("VISUAL AUTOMATION TEST COMPLETE!")
print("="*60)
print("\nThis is how JARVIS will control your PC - VISUALLY!")
print("You can SEE every mouse movement, click, and keystroke!")
