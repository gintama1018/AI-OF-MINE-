"""
🎯 JARVIS FULL SYSTEM - Arc Reactor GUI + Voice Brain
Complete JARVIS with PyQt6 reactor UI and full voice capabilities
"""

import sys
import time
import threading
import logging
from pathlib import Path
import os

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

# Load environment variables
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / '.env')

# PyQt6 imports
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer, pyqtSignal, QObject

# JARVIS components
from jarvis_ui_pyqt6 import JarvisUIQt
from wake_word_engine import WakeWordEngine
from voice_processor import VoiceProcessor

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class VoiceSignals(QObject):
    """Signals for thread-safe UI updates"""
    set_listening = pyqtSignal()
    set_processing = pyqtSignal(str)
    set_speaking = pyqtSignal(str)
    set_idle = pyqtSignal()


class JarvisFull:
    """
    🎯 FULL JARVIS SYSTEM
    - Arc Reactor PyQt6 GUI
    - Wake word detection (Hey Jarvis)
    - Voice processing with Gemini AI
    - Click reactor = Manual activation
    - Double-click = Toggle widgets
    """
    
    def __init__(self, app):
        """Initialize complete JARVIS system"""
        logger.info("="*60)
        logger.info("  🤖 JARVIS FULL SYSTEM - Initializing")
        logger.info("="*60)
        
        self.app = app
        self.ui = None
        self.voice_processor = None
        self.wake_word_engine = None
        self.is_processing = False
        
        # Thread-safe signals
        self.signals = VoiceSignals()
        
        try:
            # 1. Initialize UI
            logger.info("\n1️⃣ Initializing Arc Reactor UI...")
            self.ui = JarvisUIQt()
            
            # Connect reactor click to manual activation
            self.ui.reactor.clicked.connect(self.on_reactor_clicked)
            
            # Connect signals to UI methods
            self.signals.set_listening.connect(lambda: self.ui.set_state('listening'))
            self.signals.set_processing.connect(lambda cmd: self.ui.set_state('processing', command=cmd))
            self.signals.set_speaking.connect(lambda resp: self.ui.set_state('speaking', response=resp))
            self.signals.set_idle.connect(lambda: self.ui.set_state('idle'))
            
            # 2. Initialize Voice Processor
            logger.info("\n2️⃣ Initializing Voice Processor...")
            self.voice_processor = VoiceProcessor()
            
            # 3. Initialize Wake Word Engine
            logger.info("\n3️⃣ Initializing Wake Word Engine...")
            self.wake_word_engine = WakeWordEngine(
                wake_word="hey_jarvis",
                callback=self.on_wake_word_detected
            )
            
            # 4. Start wake word listening
            logger.info("\n4️⃣ Starting wake word detection...")
            self.wake_word_engine.start()
            
            logger.info("\n" + "="*60)
            logger.info("  ✅ JARVIS ONLINE - Full System Ready!")
            logger.info("="*60)
            logger.info("  🎤 Say 'Hey Jarvis' to voice activate")
            logger.info("  🖱️  Click reactor = Manual activation")
            logger.info("  🖱️  Double-click reactor = Toggle panels")
            logger.info("="*60 + "\n")
            
            # Show UI
            self.ui.show()
            
        except Exception as e:
            logger.error(f"\n❌ Failed to initialize JARVIS: {e}")
            raise
    
    def on_reactor_clicked(self):
        """Handle reactor click - manual mic activation"""
        if self.is_processing:
            logger.info("⏳ Already processing a command...")
            return
        
        logger.info("🎯 REACTOR CLICKED - Manual activation!")
        self.process_voice_command()
    
    def on_wake_word_detected(self):
        """Callback when wake word is detected"""
        if self.is_processing:
            logger.info("⏳ Already processing a command...")
            return
        
        logger.info("🌟 Wake word detected - Voice activation!")
        self.process_voice_command()
    
    def process_voice_command(self):
        """Process voice command with UI feedback"""
        self.is_processing = True
        
        # Run in separate thread to avoid blocking UI
        thread = threading.Thread(target=self._voice_processing_thread, daemon=True)
        thread.start()
    
    def _voice_processing_thread(self):
        """Voice processing in background thread"""
        try:
            # 1. Set listening state
            logger.info("🎤 Listening for command...")
            self.signals.set_listening.emit()
            
            # 2. Get voice input
            command_text = self.voice_processor.listen()
            
            if not command_text:
                logger.info("⚠️ No command detected")
                self.signals.set_idle.emit()
                return
            
            # 3. Set processing state
            logger.info(f"💭 Processing: {command_text}")
            self.signals.set_processing.emit(command_text)
            
            # 4. Process with AI
            response = self.voice_processor.process(command_text)
            
            # 5. Set speaking state
            logger.info(f"💬 Response: {response}")
            self.signals.set_speaking.emit(response)
            
            # 6. Speak response
            self.voice_processor.speak(response)
            
            # 7. Return to idle after speaking
            time.sleep(1)
            self.signals.set_idle.emit()
            
            logger.info("✅ Command completed\n")
            
        except Exception as e:
            logger.error(f"❌ Error processing voice: {e}")
            self.signals.set_idle.emit()
        
        finally:
            self.is_processing = False
    
    def stop(self):
        """Stop JARVIS system"""
        logger.info("🛑 Shutting down JARVIS...")
        
        if self.wake_word_engine:
            self.wake_word_engine.stop()
        
        logger.info("✅ JARVIS shutdown complete")


def main():
    """Main entry point"""
    try:
        # Create Qt Application
        app = QApplication(sys.argv)
        
        # Create and start JARVIS
        jarvis = JarvisFull(app)
        
        # Run application
        sys.exit(app.exec())
        
    except KeyboardInterrupt:
        logger.info("\n\n👋 Goodbye!")
    except Exception as e:
        logger.error(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
