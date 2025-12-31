"""
🚀 JARVIS ULTIMATE - WORKING VERSION
Arc Reactor UI + Voice + REAL Automation
"""

import sys
import time
import threading
import logging
from pathlib import Path

# Add paths
sys.path.append(str(Path(__file__).parent.parent))

# Minimal Arc Reactor UI (Tkinter)
from jarvis_ui import JarvisUI

# Voice system
try:
    import speech_recognition as sr
    import pyttsx3
    HAS_VOICE = True
except:
    HAS_VOICE = False

# SIMPLE automation (psutil + pyautogui for Start Menu)
try:
    import psutil
    import subprocess
    import os
    import pyautogui
    import time as time_module
    HAS_AUTOMATION = True
except:
    HAS_AUTOMATION = False

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class JARVISUltimate:
    """
    🎯 JARVIS ULTIMATE - WORKING SYSTEM
    - Minimal Arc Reactor UI (Tkinter)
    - Voice Recognition + TTS
    - REAL System Automation (psutil)
    - App Control (subprocess)
    """
    
    def __init__(self):
        """Initialize complete JARVIS"""
        logger.info("="*60)
        logger.info("  🚀 JARVIS ULTIMATE - Loading")
        logger.info("="*60)
        
        self.ui = None
        self.is_processing = False
        
        # Voice
        self.recognizer = None
        self.tts_engine = None
        
        try:
            # 1. UI - MINIMAL ARC REACTOR
            logger.info("\n1️⃣ Loading Minimal Arc Reactor UI...")
            self.ui = JarvisUI(width=480, height=480, topmost=True)
            self.ui.set_click_callback(self.on_reactor_clicked)
            
            # 2. Voice
            if HAS_VOICE:
                logger.info("\n2️⃣ Loading Voice System...")
                self.recognizer = sr.Recognizer()
                self.tts_engine = pyttsx3.init()
                self.tts_engine.setProperty('rate', 175)
                self.tts_engine.setProperty('volume', 1.0)
            
            logger.info("\n" + "="*60)
            logger.info("  ✅ JARVIS ULTIMATE ONLINE!")
            logger.info("="*60)
            logger.info("  🎤 Voice: " + ("✅" if HAS_VOICE else "❌"))
            logger.info("  🤖 Automation: " + ("✅" if HAS_AUTOMATION else "❌"))
            logger.info("  🖱️  Click reactor = Activate")
            logger.info("="*60 + "\n")
            
        except Exception as e:
            logger.error(f"❌ Init failed: {e}")
            raise
    
    def on_reactor_clicked(self):
        """Reactor clicked - activate voice"""
        if self.is_processing:
            return
        
        logger.info("🎯 REACTOR ACTIVATED!")
        
        if HAS_VOICE:
            self.process_voice_command()
        else:
            logger.info("Voice not available")
    
    def process_voice_command(self):
        """Process voice with automation"""
        self.is_processing = True
        thread = threading.Thread(target=self._voice_thread, daemon=True)
        thread.start()
    
    def _voice_thread(self):
        """Voice processing thread"""
        try:
            # Listen
            logger.info("🎤 Listening...")
            self.ui.set_listening()
            
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            command = self.recognizer.recognize_google(audio)
            logger.info(f"✅ Command: {command}")
            
            # Processing
            response = self.process_command(command)
            
            # Speaking
            logger.info(f"💬 Response: {response}")
            
            self.tts_engine.say(response)
            self.tts_engine.runAndWait()
            
            time.sleep(1)
            self.ui.set_idle()
            
        except sr.WaitTimeoutError:
            logger.warning("⏰ Timeout")
            self.ui.set_idle()
        except Exception as e:
            logger.error(f"❌ Error: {e}")
            self.ui.set_idle()
        finally:
            self.is_processing = False
    
    def process_command(self, command: str) -> str:
        """Process command with REAL automation"""
        cmd = command.lower()
        
        # Greetings
        if any(word in cmd for word in ['hello', 'hi', 'hey']):
            return "Hello Sir, all systems operational."
        
        elif 'how are you' in cmd:
            return "All systems functioning perfectly, Sir."
        
        # Time/Date
        elif 'time' in cmd:
            from datetime import datetime
            return f"The time is {datetime.now().strftime('%I:%M %p')}"
        
        elif 'date' in cmd:
            from datetime import datetime
            return f"Today is {datetime.now().strftime('%B %d, %Y')}"
        
        # REAL AUTOMATION (if available)
        if HAS_AUTOMATION:
            
            # System Stats (REAL psutil)
            if 'cpu' in cmd or 'processor' in cmd:
                usage = psutil.cpu_percent(interval=1)
                return f"CPU usage is {usage}%"
            
            elif 'memory' in cmd or 'ram' in cmd:
                mem = psutil.virtual_memory()
                return f"Memory usage is {mem.percent}%, {mem.available / (1024**3):.1f} GB available"
            
            elif 'battery' in cmd:
                battery = psutil.sensors_battery()
                if battery:
                    return f"Battery is at {battery.percent}%, {'charging' if battery.power_plugged else 'not charging'}"
                else:
                    return "No battery detected"
            
            elif 'disk' in cmd or 'storage' in cmd:
                disk = psutil.disk_usage('C:\\')
                return f"Disk usage is {disk.percent}%, {disk.free / (1024**3):.1f} GB free"
            
            # App Control (Start Menu Search - PROPER WAY)
            elif 'open' in cmd:
                app_name = None
                response_text = None
                
                if 'chrome' in cmd or 'browser' in cmd:
                    app_name = 'chrome'
                    response_text = "Opening Chrome browser"
                elif 'notepad' in cmd:
                    app_name = 'notepad'
                    response_text = "Opening Notepad"
                elif 'calculator' in cmd or 'calc' in cmd:
                    app_name = 'calculator'
                    response_text = "Opening Calculator"
                elif 'explorer' in cmd or 'file' in cmd:
                    app_name = 'explorer'
                    response_text = "Opening File Explorer"
                elif 'paint' in cmd:
                    app_name = 'paint'
                    response_text = "Opening Paint"
                elif 'word' in cmd:
                    app_name = 'word'
                    response_text = "Opening Word"
                elif 'excel' in cmd:
                    app_name = 'excel'
                    response_text = "Opening Excel"
                elif 'powerpoint' in cmd:
                    app_name = 'powerpoint'
                    response_text = "Opening PowerPoint"
                
                if app_name:
                    try:
                        # Press Windows key to open Start Menu
                        pyautogui.press('win')
                        time_module.sleep(0.3)
                        
                        # Type app name
                        pyautogui.write(app_name, interval=0.05)
                        time_module.sleep(0.5)
                        
                        # Press Enter to launch
                        pyautogui.press('enter')
                        
                        return response_text
                    except Exception as e:
                        return f"Could not open {app_name}: {str(e)}"
            
            elif 'close' in cmd:
                if 'chrome' in cmd:
                    try:
                        subprocess.run(['taskkill', '/F', '/IM', 'chrome.exe'], 
                                     capture_output=True)
                        return "Closing Chrome"
                    except:
                        return "Could not close Chrome"
                
                elif 'notepad' in cmd:
                    try:
                        subprocess.run(['taskkill', '/F', '/IM', 'notepad.exe'],
                                     capture_output=True)
                        return "Closing Notepad"
                    except:
                        return "Could not close Notepad"
        
        # Default
        return f"Understood: {command}"


def main():
    """Main entry point"""
    try:
        jarvis = JARVISUltimate()
        
        # Start Tkinter mainloop
        jarvis.ui.run()
        
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
