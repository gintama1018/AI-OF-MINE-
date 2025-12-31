"""
JARVIS Native Assistant - Main Application
OS-level AI assistant with wake-word detection
Runs as background process, shows UI overlay on wake word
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


class JarvisNativeAssistant:
    """
    Main JARVIS Native Assistant
    - Wake word detection (always listening)
    - Native UI overlay (Siri-like animation)
    - Voice processing with Gemini AI
    - Can control system, play music, etc.
    """
    
    def __init__(self):
        """Initialize JARVIS assistant"""
        logger.info("="*60)
        logger.info("  🤖 JARVIS Native Assistant - Initializing")
        logger.info("="*60)
        
        # Initialize components
        self.voice_processor = None
        self.wake_word_engine = None
        self.is_processing = False
        
        try:
            # Initialize Voice Processor with UI enabled
            logger.info("\n1️⃣ Initializing Voice Processor with UI overlay...")
            self.voice_processor = VoiceProcessor(enable_ui=True)
            
            # Initialize Wake Word Engine (with callback)
            logger.info("\n2️⃣ Initializing Wake Word Engine...")
            self.wake_word_engine = WakeWordEngine(
                wake_word="hey_jarvis",
                callback=self.on_wake_word_detected
            )
            
            logger.info("\n" + "="*60)
            logger.info("  ✅ JARVIS Ready - Say 'Hey Jarvis' to activate")
            logger.info("  💡 NEW: Conversation Mode - Keep talking after wake word!")
            logger.info("  💡 Say 'goodbye' or 'that's all' to end conversation")
            logger.info("="*60 + "\n")
            
        except Exception as e:
            logger.error(f"\n❌ Failed to initialize JARVIS: {e}")
            raise
    
    def on_wake_word_detected(self):
        """
        Callback when wake word is detected
        Starts CONVERSATION MODE - keeps mic active for back-and-forth chat
        """
        # Prevent multiple simultaneous activations
        if self.is_processing:
            logger.info("⏳ Already in conversation...")
            return
        
        self.is_processing = True
        
        try:
            logger.info("🌟 Wake word detected - Starting conversation!")
            
            # PAUSE wake word engine to release microphone
            if self.wake_word_engine:
                self.wake_word_engine.pause()
                # Give it a moment to release the stream
                time.sleep(0.5)
            
            logger.info("💬 CONVERSATION MODE: Keep talking! Say 'goodbye' to exit\n")
            
            # Start continuous conversation
            self.voice_processor.conversation_loop()
            
            logger.info("\n✅ Conversation ended - Ready for next 'Hey Jarvis'\n")
            
        except Exception as e:
            logger.error(f"❌ Error in conversation: {e}")
        
        finally:
            # RESUME wake word engine
            if self.wake_word_engine:
                self.wake_word_engine.resume()
                
            # CRITICAL: Reset processing flag so we can detect next wake word!
            self.is_processing = False
    
    def start(self):
        """Start JARVIS - begins listening for wake word"""
        logger.info("🚀 Starting JARVIS assistant...")
        logger.info("👂 Wake word detection: ACTIVE")
        logger.info("💬 Mode: CONTINUOUS CONVERSATION (keeps mic active)")
        logger.info("🎨 UI: Picture-in-Picture overlay enabled")
        logger.info("💡 Say 'Hey Jarvis' → Talk freely → Say 'goodbye' to exit")
        
        # Start wake word engine
        self.wake_word_engine.start()
        
        logger.info("\n✨ Say 'Hey Jarvis' to start conversation\n")
        logger.info("💡 Mic auto-turns off after 5 seconds or after response")
        logger.info("🖼️ UI overlay stays on top - drag to reposition\n")
        
        # Keep main thread alive and update UI
        try:
            while True:
                # Update UI if available
                if self.voice_processor and self.voice_processor.ui_ready:
                    self.voice_processor.ui.update_ui()
                time.sleep(0.1)  # 100ms update rate for smooth UI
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
        # Create and start JARVIS
        jarvis = JarvisNativeAssistant()
        jarvis.start()
        
    except KeyboardInterrupt:
        logger.info("\n\n👋 Goodbye!")
    except Exception as e:
        logger.error(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
