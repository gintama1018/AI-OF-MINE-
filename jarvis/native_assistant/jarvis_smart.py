"""
🎯 JARVIS SMART SYSTEM - Arc Reactor + Voice (No Wake Word for now)
Works without wake word - Click reactor to activate voice
"""

import sys
import time
import threading
import logging
from pathlib import Path

# PyQt6 imports
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer, pyqtSignal, QObject

# JARVIS components
from jarvis_ui_pyqt6 import JarvisUIQt

# Try to import voice components
try:
    sys.path.append(str(Path(__file__).parent.parent))
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent.parent / '.env')
    
    import speech_recognition as sr
    import pyttsx3
    HAS_VOICE = True
except Exception as e:
    print(f"⚠️ Voice system not fully available: {e}")
    HAS_VOICE = False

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


class SimpleVoiceProcessor:
    """Simple voice processor without heavy dependencies"""
    
    def __init__(self):
        """Initialize voice processor"""
        try:
            self.recognizer = sr.Recognizer()
            self.engine = pyttsx3.init()
            
            # Configure TTS
            self.engine.setProperty('rate', 175)  # Speed
            self.engine.setProperty('volume', 1.0)  # Volume
            
            # Try to set British voice
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if 'david' in voice.name.lower() or 'george' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
            
            logger.info("✅ Voice processor initialized")
            
        except Exception as e:
            logger.error(f"❌ Voice init failed: {e}")
            raise
    
    def listen(self, timeout=5):
        """Listen for voice input"""
        try:
            with sr.Microphone() as source:
                logger.info("🎤 Adjusting for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                logger.info("👂 Listening...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
                
                logger.info("🔍 Recognizing...")
                text = self.recognizer.recognize_google(audio)
                logger.info(f"✅ Heard: {text}")
                return text
                
        except sr.WaitTimeoutError:
            logger.warning("⏰ Listening timeout")
            return None
        except sr.UnknownValueError:
            logger.warning("❓ Could not understand audio")
            return None
        except Exception as e:
            logger.error(f"❌ Listen error: {e}")
            return None
    
    def speak(self, text):
        """Speak text"""
        try:
            logger.info(f"🔊 Speaking: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"❌ Speak error: {e}")
    
    def process_command(self, command):
        """Process command with simple logic"""
        cmd_lower = command.lower()
        
        # Simple command responses
        if 'hello' in cmd_lower or 'hi' in cmd_lower:
            return "Hello Sir, JARVIS at your service."
        
        elif 'time' in cmd_lower:
            from datetime import datetime
            now = datetime.now()
            return f"The time is {now.strftime('%I:%M %p')}"
        
        elif 'date' in cmd_lower:
            from datetime import datetime
            now = datetime.now()
            return f"Today is {now.strftime('%A, %B %d, %Y')}"
        
        elif 'how are you' in cmd_lower:
            return "All systems operational, Sir. Operating at peak efficiency."
        
        elif 'thank' in cmd_lower:
            return "You're welcome, Sir."
        
        elif 'goodbye' in cmd_lower or 'bye' in cmd_lower:
            return "Goodbye Sir, shutting down."
        
        else:
            return f"I heard: {command}. Processing capabilities limited in this mode, Sir."


class JarvisSmartSystem:
    """
    🎯 JARVIS SMART SYSTEM
    - Arc Reactor PyQt6 GUI
    - Click-to-activate voice
    - Speech recognition + TTS
    - No wake word (for stability)
    """
    
    def __init__(self, app):
        """Initialize JARVIS Smart System"""
        logger.info("="*60)
        logger.info("  🤖 JARVIS SMART SYSTEM - Initializing")
        logger.info("="*60)
        
        self.app = app
        self.ui = None
        self.voice = None
        self.is_processing = False
        
        # Thread-safe signals
        self.signals = VoiceSignals()
        
        try:
            # 1. Initialize UI
            logger.info("\n1️⃣ Initializing Arc Reactor UI...")
            self.ui = JarvisUIQt()
            
            # Connect reactor click
            self.ui.reactor.clicked.connect(self.on_reactor_clicked)
            
            # Connect signals to UI
            self.signals.set_listening.connect(lambda: self.ui.set_state('listening'))
            self.signals.set_processing.connect(lambda cmd: self.ui.set_state('processing', command=cmd))
            self.signals.set_speaking.connect(lambda resp: self.ui.set_state('speaking', response=resp))
            self.signals.set_idle.connect(lambda: self.ui.set_state('idle'))
            
            # 2. Initialize Voice (if available)
            if HAS_VOICE:
                logger.info("\n2️⃣ Initializing Voice Processor...")
                try:
                    self.voice = SimpleVoiceProcessor()
                    logger.info("✅ Voice system ready!")
                except Exception as e:
                    logger.error(f"❌ Voice init failed: {e}")
                    self.voice = None
            else:
                logger.warning("⚠️ Voice system not available")
            
            logger.info("\n" + "="*60)
            if self.voice:
                logger.info("  ✅ JARVIS SMART SYSTEM ONLINE!")
                logger.info("="*60)
                logger.info("  🖱️  Click reactor = Voice activation")
                logger.info("  🖱️  Double-click = Toggle panels")
            else:
                logger.info("  ✅ JARVIS UI ONLY MODE")
                logger.info("="*60)
                logger.info("  🖱️  Click reactor = Test animation")
                logger.info("  🖱️  Double-click = Toggle panels")
            logger.info("="*60 + "\n")
            
            # Show UI
            self.ui.show()
            
        except Exception as e:
            logger.error(f"\n❌ Failed to initialize: {e}")
            raise
    
    def on_reactor_clicked(self):
        """Handle reactor click"""
        if self.is_processing:
            logger.info("⏳ Already processing...")
            return
        
        logger.info("🎯 REACTOR CLICKED!")
        
        if self.voice:
            self.process_voice_command()
        else:
            # Simulate animation if no voice
            logger.info("📺 UI-only mode - Simulating states")
            self.signals.set_listening.emit()
            QTimer.singleShot(2000, lambda: self.signals.set_processing.emit("Test command"))
            QTimer.singleShot(4000, lambda: self.signals.set_speaking.emit("Voice system not available"))
            QTimer.singleShot(6000, lambda: self.signals.set_idle.emit())
    
    def process_voice_command(self):
        """Process voice command"""
        self.is_processing = True
        thread = threading.Thread(target=self._voice_thread, daemon=True)
        thread.start()
    
    def _voice_thread(self):
        """Voice processing thread"""
        try:
            # 1. Listening
            logger.info("🎤 Activating microphone...")
            self.signals.set_listening.emit()
            
            command = self.voice.listen(timeout=5)
            
            if not command:
                logger.info("⚠️ No command detected")
                self.signals.set_idle.emit()
                return
            
            # 2. Processing
            logger.info(f"💭 Processing: {command}")
            self.signals.set_processing.emit(command)
            time.sleep(0.5)  # Simulate processing
            
            response = self.voice.process_command(command)
            
            # 3. Speaking
            logger.info(f"💬 Response: {response}")
            self.signals.set_speaking.emit(response)
            
            self.voice.speak(response)
            
            # 4. Return to idle
            time.sleep(1)
            self.signals.set_idle.emit()
            
            logger.info("✅ Command completed\n")
            
        except Exception as e:
            logger.error(f"❌ Voice processing error: {e}")
            self.signals.set_idle.emit()
        
        finally:
            self.is_processing = False


def main():
    """Main entry point"""
    try:
        # Create Qt Application
        app = QApplication(sys.argv)
        app.setApplicationName("JARVIS Smart System")
        
        # Create JARVIS
        jarvis = JarvisSmartSystem(app)
        
        # Run
        sys.exit(app.exec())
        
    except KeyboardInterrupt:
        logger.info("\n\n👋 Goodbye!")
    except Exception as e:
        logger.error(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
