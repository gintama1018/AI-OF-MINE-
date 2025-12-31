"""
🎯 JARVIS ULTIMATE - Arc Reactor UI + Voice + Full Automation
The complete Tony Stark experience!
"""

import sys
import time
import threading
import logging
from pathlib import Path

# Add paths
sys.path.append(str(Path(__file__).parent.parent))

# PyQt6
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer, pyqtSignal, QObject

# JARVIS UI
from jarvis_ui_pyqt6 import JarvisUIQt

# Voice system
try:
    import speech_recognition as sr
    import pyttsx3
    HAS_VOICE = True
except:
    HAS_VOICE = False

# Automation system
try:
    from services.automation.jarvis_advanced import JARVISAdvanced
    from services.automation.app_control import AppControl
    from services.automation.file_manager import FileManager
    from services.automation.system_monitor import SystemMonitor
    HAS_AUTOMATION = True
except Exception as e:
    print(f"⚠️ Automation not available: {e}")
    HAS_AUTOMATION = False

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class VoiceSignals(QObject):
    """Signals for thread-safe UI updates"""
    set_listening = pyqtSignal()
    set_processing = pyqtSignal(str)
    set_speaking = pyqtSignal(str)
    set_idle = pyqtSignal()


class JARVISUltimate:
    """
    🎯 JARVIS ULTIMATE SYSTEM
    - Arc Reactor UI (PyQt6)
    - Voice Recognition + TTS
    - Full System Automation
    - Screen AI
    - Smart Scheduler
    - Advanced Browser Control
    - System Optimizer
    """
    
    def __init__(self, app):
        """Initialize complete JARVIS"""
        logger.info("="*60)
        logger.info("  🚀 JARVIS ULTIMATE - Full System Loading")
        logger.info("="*60)
        
        self.app = app
        self.ui = None
        self.is_processing = False
        
        # Voice
        self.recognizer = None
        self.tts_engine = None
        
        # Automation
        self.jarvis_advanced = None
        self.app_control = None
        self.file_manager = None
        self.system_monitor = None
        
        # Signals
        self.signals = VoiceSignals()
        
        try:
            # 1. UI
            logger.info("\n1️⃣ Loading Arc Reactor UI...")
            self.ui = JarvisUIQt()
            self.ui.reactor.clicked.connect(self.on_reactor_clicked)
            
            # Connect signals
            self.signals.set_listening.connect(lambda: self.ui.set_state('listening'))
            self.signals.set_processing.connect(lambda cmd: self.ui.set_state('processing', command=cmd))
            self.signals.set_speaking.connect(lambda resp: self.ui.set_state('speaking', response=resp))
            self.signals.set_idle.connect(lambda: self.ui.set_state('idle'))
            
            # 2. Voice
            if HAS_VOICE:
                logger.info("\n2️⃣ Loading Voice System...")
                self.recognizer = sr.Recognizer()
                self.tts_engine = pyttsx3.init()
                self.tts_engine.setProperty('rate', 175)
                self.tts_engine.setProperty('volume', 1.0)
            
            # 3. Automation
            if HAS_AUTOMATION:
                logger.info("\n3️⃣ Loading Automation Systems...")
                self.jarvis_advanced = JARVISAdvanced(voice_controller=self)
                self.app_control = AppControl()
                self.file_manager = FileManager()
                self.system_monitor = SystemMonitor()
            
            logger.info("\n" + "="*60)
            logger.info("  ✅ JARVIS ULTIMATE ONLINE!")
            logger.info("="*60)
            logger.info("  🎤 Voice: " + ("✅" if HAS_VOICE else "❌"))
            logger.info("  🤖 Automation: " + ("✅" if HAS_AUTOMATION else "❌"))
            logger.info("  🖱️  Click reactor = Activate")
            logger.info("="*60 + "\n")
            
            self.ui.show()
            
        except Exception as e:
            logger.error(f"❌ Init failed: {e}")
            raise
    
    def on_reactor_clicked(self):
        """Reactor clicked"""
        if self.is_processing:
            return
        
        logger.info("🎯 REACTOR ACTIVATED!")
        
        if HAS_VOICE:
            self.process_voice_command()
        else:
            logger.info("Voice not available")
    
    def process_voice_command(self):
        """Process voice with full automation"""
        self.is_processing = True
        thread = threading.Thread(target=self._voice_thread, daemon=True)
        thread.start()
    
    def _voice_thread(self):
        """Voice processing with automation"""
        try:
            # Listen
            logger.info("🎤 Listening...")
            self.signals.set_listening.emit()
            
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            command = self.recognizer.recognize_google(audio)
            logger.info(f"✅ Command: {command}")
            
            # Processing
            self.signals.set_processing.emit(command)
            response = self.process_command(command)
            
            # Speaking
            logger.info(f"💬 Response: {response}")
            self.signals.set_speaking.emit(response)
            
            self.tts_engine.say(response)
            self.tts_engine.runAndWait()
            
            time.sleep(1)
            self.signals.set_idle.emit()
            
        except sr.WaitTimeoutError:
            logger.warning("⏰ Timeout")
            self.signals.set_idle.emit()
        except Exception as e:
            logger.error(f"❌ Error: {e}")
            self.signals.set_idle.emit()
        finally:
            self.is_processing = False
    
    def process_command(self, command: str) -> str:
        """Process command with full automation capabilities"""
        cmd = command.lower()
        
        # Voice commands
        if 'hello' in cmd or 'hi' in cmd:
            return "Hello Sir, all systems operational."
        
        elif 'time' in cmd:
            from datetime import datetime
            return f"The time is {datetime.now().strftime('%I:%M %p')}"
        
        # Automation commands (if available)
        if HAS_AUTOMATION:
            
            # System monitoring
            if 'cpu' in cmd or 'processor' in cmd:
                info = self.system_monitor.get_cpu_info()
                return f"CPU usage is {info['usage_percent']}%, temperature {info.get('temperature', 'unknown')}"
            
            elif 'memory' in cmd or 'ram' in cmd:
                info = self.system_monitor.get_memory_info()
                return f"Memory usage is {info['usage_percent']}%, {info['available_gb']:.1f} GB available"
            
            # App control
            elif 'open' in cmd:
                # Extract app name
                if 'chrome' in cmd or 'browser' in cmd:
                    self.app_control.open_app('chrome')
                    return "Opening Chrome browser"
                elif 'notepad' in cmd:
                    self.app_control.open_app('notepad')
                    return "Opening Notepad"
                elif 'calculator' in cmd:
                    self.app_control.open_app('calculator')
                    return "Opening Calculator"
            
            elif 'close' in cmd:
                if 'chrome' in cmd:
                    self.app_control.close_app('Chrome')
                    return "Closing Chrome"
            
            # File operations
            elif 'organize' in cmd and 'download' in cmd:
                self.file_manager.organize_downloads()
                return "Downloads folder organized, Sir"
            
            # Screen AI
            elif 'what do you see' in cmd or 'analyze screen' in cmd:
                result = self.jarvis_advanced.what_do_you_see()
                return f"I see: {result[:200]}"  # First 200 chars
            
            elif 'click' in cmd:
                # Extract text to click
                parts = cmd.split('click')
                if len(parts) > 1:
                    text = parts[1].strip()
                    success = self.jarvis_advanced.find_and_click(text)
                    return f"{'Clicked' if success else 'Could not find'} {text}"
        
        # Default
        return f"Processing: {command}"


def main():
    """Entry point"""
    try:
        app = QApplication(sys.argv)
        app.setApplicationName("JARVIS Ultimate")
        
        jarvis = JARVISUltimate(app)
        
        sys.exit(app.exec())
        
    except Exception as e:
        logger.error(f"❌ Fatal: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
