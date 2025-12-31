"""
JARVIS Native Assistant - Voice-Only Mode
No UI overlay - pure voice interaction
Better for debugging and systems where UI might have issues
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

from wake_word_engine import WakeWordEngine
from voice_processor import VoiceProcessor

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class JarvisVoiceOnly:
    """
    JARVIS Voice-Only Mode
    - Wake word detection
    - Voice processing
    - NO UI overlay
    """
    
    def __init__(self):
        """Initialize JARVIS voice-only"""
        logger.info("="*60)
        logger.info("  🤖 JARVIS Voice-Only Mode - Initializing")
        logger.info("="*60)
        
        self.voice_processor = None
        self.wake_word_engine = None
        self.is_processing = False
        
        try:
            # Initialize Voice Processor
            logger.info("\n1️⃣ Initializing Voice Processor...")
            self.voice_processor = VoiceProcessor()
            
            # Initialize Wake Word Engine
            logger.info("\n2️⃣ Initializing Wake Word Engine...")
            self.wake_word_engine = WakeWordEngine(
                wake_word="hey_jarvis",
                callback=self.on_wake_word_detected
            )
            
            logger.info("\n" + "="*60)
            logger.info("  ✅ JARVIS Ready - Say 'Hey Jarvis' to activate")
            logger.info("="*60 + "\n")
            
        except Exception as e:
            logger.error(f"\n❌ Failed to initialize JARVIS: {e}")
            raise
    
    def on_wake_word_detected(self):
        """Callback when wake word is detected"""
        if self.is_processing:
            logger.info("⏳ Already processing a command...")
            return
        
        self.is_processing = True
        
        try:
            logger.info("🌟 Wake word detected - Activating JARVIS!")
            logger.info("🎤 Listening for your command...")
            
            # Process voice command (no UI)
            success = self.voice_processor.process_voice_command(callback_ui=None)
            
            if success:
                logger.info("✅ Command processed successfully")
            else:
                logger.info("⚠️ No command detected")
            
        except Exception as e:
            logger.error(f"❌ Error processing wake word: {e}")
        
        finally:
            self.is_processing = False
            logger.info("💤 Ready for next command\n")
    
    def start(self):
        """Start JARVIS - begins listening for wake word"""
        logger.info("🚀 Starting JARVIS voice-only mode...")
        
        # Start wake word engine
        self.wake_word_engine.start()
        
        logger.info("👂 JARVIS is now listening for wake word...")
        logger.info("💡 Say 'Hey Jarvis' or 'Jarvis' to activate\n")
        
        # Keep main thread alive
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("\n\n👋 Shutting down JARVIS...")
            self.stop()
    
    def stop(self):
        """Stop JARVIS assistant"""
        logger.info("🛑 Stopping wake word engine...")
        if self.wake_word_engine:
            self.wake_word_engine.stop()
        
        logger.info("✅ JARVIS shutdown complete")


def main():
    """Main entry point"""
    try:
        # Create and start JARVIS (voice-only mode)
        jarvis = JarvisVoiceOnly()
        jarvis.start()
        
    except KeyboardInterrupt:
        logger.info("\n\n👋 Goodbye!")
    except Exception as e:
        logger.error(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
