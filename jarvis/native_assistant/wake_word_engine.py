"""
Native Wake Word Engine - Always-On Background Listener
Detects "Hey Jarvis" / "Jarvis" wake word to trigger the assistant
Uses OpenWakeWord for local, privacy-first detection
"""

import openwakeword
from openwakeword.model import Model
import pyaudio
import numpy as np
import threading
import time
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WakeWordEngine:
    """
    Lightweight wake-word detection engine that runs 24/7
    Similar to "Hey Siri" - always listening for the trigger phrase
    """
    
    def __init__(self, wake_word="jarvis", callback=None):
        """
        Initialize wake word engine
        
        Args:
            wake_word: Name of wake word model to use
            callback: Function to call when wake word is detected
        """
        self.wake_word = wake_word
        self.callback = callback
        self.is_running = False
        self.thread = None
        
        # Audio configuration (optimized for wake word detection)
        self.FORMAT = pyaudio.paInt16
        self.CHANNELS = 1
        self.RATE = 16000  # 16kHz for wake word models
        self.CHUNK = 1280  # 80ms chunks for real-time processing
        
        # Initialize audio
        self.audio = pyaudio.PyAudio()
        
        # Initialize OpenWakeWord model
        logger.info("🎧 Loading wake word model...")
        self.model = Model(
            wakeword_models=[wake_word],  # Can add multiple: ["hey_jarvis", "jarvis"]
            inference_framework='onnx'
        )
        logger.info(f"✅ Wake word '{wake_word}' loaded and ready")
        
        # Detection settings
        self.threshold = 0.2  # Detection confidence threshold (0-1) - LOWERED even more
        self.cooldown = 2.0  # Seconds to wait after detection before listening again
        self.last_detection = 0
        self.debug_counter = 0  # For periodic debug output
        
    def start(self):
        """Start listening for wake word in background"""
        if self.is_running:
            logger.warning("⚠️ Wake word engine already running")
            return
        
        self.is_running = True
        self.is_paused = False
        self.thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.thread.start()
        logger.info("🎤 Wake word engine started - listening for wake word...")
        
    def stop(self):
        """Stop listening"""
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=2)
        logger.info("🛑 Wake word engine stopped")
        
    def pause(self):
        """Pause listening (release microphone)"""
        self.is_paused = True
        logger.info("⏸️ Wake word engine paused")
        
    def resume(self):
        """Resume listening (reclaim microphone)"""
        self.is_paused = False
        logger.info("▶️ Wake word engine resumed")
        
    def _listen_loop(self):
        """Main listening loop - runs continuously in background"""
        stream = None
        
        try:
            logger.info("🎤 Using Microphone Array (Intel Smart Sound)")
            
            while self.is_running:
                # Handle Paused State
                if self.is_paused:
                    if stream:
                        stream.stop_stream()
                        stream.close()
                        stream = None
                    time.sleep(0.1)
                    continue
                
                # Open stream if not open
                if stream is None:
                    try:
                        stream = self.audio.open(
                            format=self.FORMAT,
                            channels=self.CHANNELS,
                            rate=self.RATE,
                            input=True,
                            input_device_index=1,
                            frames_per_buffer=self.CHUNK
                        )
                        logger.info("👂 Listening for wake word...")
                    except Exception as e:
                        logger.error(f"❌ Failed to open stream: {e}")
                        time.sleep(1)
                        continue

                try:
                    # Read audio chunk
                    audio_data = stream.read(self.CHUNK, exception_on_overflow=False)
                    audio_array = np.frombuffer(audio_data, dtype=np.int16)
                    
                    # Run wake word detection
                    predictions = self.model.predict(audio_array)
                    
                    # Debug output every 50 chunks (~4 seconds)
                    self.debug_counter += 1
                    if self.debug_counter % 50 == 0:
                        max_score = max(predictions.values()) if predictions else 0
                        # logger.info(f"🔊 Listening... (max confidence: {max_score:.3f}, threshold: {self.threshold})")
                    
                    # Check if wake word detected
                    for wake_word, score in predictions.items():
                        if score > self.threshold:
                            # Check cooldown
                            current_time = time.time()
                            if current_time - self.last_detection > self.cooldown:
                                self.last_detection = current_time
                                logger.info(f"🎯 Wake word detected! (confidence: {score:.2f})")
                                
                                # Trigger callback
                                if self.callback:
                                    # Run in thread to not block loop (though we might pause immediately after)
                                    threading.Thread(
                                        target=self.callback,
                                        daemon=True
                                    ).start()
                
                except Exception as e:
                    if self.is_running and not self.is_paused:
                        logger.error(f"❌ Error in listen loop: {e}")
                        time.sleep(0.1)
            
            # Clean up on exit
            if stream:
                stream.stop_stream()
                stream.close()
            
        except Exception as e:
            logger.error(f"❌ Fatal error in wake word engine: {e}")
            self.is_running = False
    
    def __del__(self):
        """Clean up resources"""
        self.stop()
        if hasattr(self, 'audio'):
            self.audio.terminate()


# Test function
def on_wake_word_detected():
    """Callback when wake word is heard"""
    print("🌟 WAKE WORD DETECTED - Activating JARVIS...")
    # This is where we'll trigger the UI and voice processing


if __name__ == "__main__":
    # Test the wake word engine
    print("="*60)
    print("  JARVIS Wake Word Engine - Test Mode")
    print("="*60)
    print("\n💡 Say 'Jarvis' to test wake word detection")
    print("   Press Ctrl+C to stop\n")
    
    engine = WakeWordEngine(callback=on_wake_word_detected)
    engine.start()
    
    try:
        # Keep running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")
        engine.stop()
