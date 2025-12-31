"""
🎙️ JARVIS Wake Word Detection System
Listens for "Hey JARVIS" or custom wake words to activate the assistant
"""

import os
import struct
import pyaudio
import pvporcupine
from typing import Optional, Callable, List
from enum import Enum
from dataclasses import dataclass
import asyncio
import threading
from pathlib import Path


class WakeWordEngine(str, Enum):
    """Supported wake word engines"""
    PORCUPINE = "porcupine"
    SNOWBOY = "snowboy"


@dataclass
class WakeWordConfig:
    """Wake word configuration"""
    engine: WakeWordEngine = WakeWordEngine.PORCUPINE
    wake_words: List[str] = None
    sensitivity: float = 0.7  # 0.0 to 1.0
    audio_device_index: Optional[int] = None
    
    def __post_init__(self):
        if self.wake_words is None:
            self.wake_words = ["jarvis"]


class WakeWordDetector:
    """
    Wake word detection using Porcupine
    
    Features:
    - Always-listening mode with low CPU usage
    - Customizable sensitivity
    - Multiple wake word support
    - Callback-based activation
    """
    
    def __init__(self, config: Optional[WakeWordConfig] = None):
        """Initialize wake word detector"""
        self.config = config or WakeWordConfig()
        self.porcupine: Optional[pvporcupine.Porcupine] = None
        self.audio_stream: Optional[pyaudio.Stream] = None
        self.pa: Optional[pyaudio.PyAudio] = None
        self.is_listening = False
        self.on_wake_word: Optional[Callable] = None
        self._listen_thread: Optional[threading.Thread] = None
        
        # Get Porcupine access key from environment
        self.access_key = os.getenv("PORCUPINE_ACCESS_KEY", "")
        if not self.access_key:
            print("⚠️  Warning: PORCUPINE_ACCESS_KEY not set. Get one from https://console.picovoice.ai/")
    
    def initialize(self):
        """Initialize Porcupine engine"""
        try:
            # Create Porcupine instance with built-in wake words
            # For custom wake words, you need to train them at https://console.picovoice.ai/
            keywords = self.config.wake_words
            
            self.porcupine = pvporcupine.create(
                access_key=self.access_key,
                keywords=keywords,
                sensitivities=[self.config.sensitivity] * len(keywords)
            )
            
            print(f"✅ Porcupine initialized with wake words: {', '.join(keywords)}")
            print(f"   Sensitivity: {self.config.sensitivity}")
            
            # Initialize PyAudio
            self.pa = pyaudio.PyAudio()
            
            # Open audio stream
            self.audio_stream = self.pa.open(
                rate=self.porcupine.sample_rate,
                channels=1,
                format=pyaudio.paInt16,
                input=True,
                frames_per_buffer=self.porcupine.frame_length,
                input_device_index=self.config.audio_device_index
            )
            
            print(f"✅ Audio stream opened (rate: {self.porcupine.sample_rate} Hz)")
            
        except Exception as e:
            print(f"❌ Failed to initialize Porcupine: {e}")
            raise
    
    def start_listening(self, callback: Callable[[str], None]):
        """
        Start listening for wake words
        
        Args:
            callback: Function to call when wake word detected
                     Receives wake word name as argument
        """
        if self.is_listening:
            print("⚠️  Already listening")
            return
        
        if not self.porcupine:
            self.initialize()
        
        self.on_wake_word = callback
        self.is_listening = True
        
        # Start listening in separate thread
        self._listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self._listen_thread.start()
        
        print("🎤 Wake word detection started. Say 'JARVIS' to activate...")
    
    def _listen_loop(self):
        """Main listening loop (runs in separate thread)"""
        try:
            while self.is_listening:
                # Read audio frame
                pcm = self.audio_stream.read(
                    self.porcupine.frame_length,
                    exception_on_overflow=False
                )
                pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm)
                
                # Detect wake word
                keyword_index = self.porcupine.process(pcm)
                
                if keyword_index >= 0:
                    wake_word = self.config.wake_words[keyword_index]
                    print(f"🎯 Wake word detected: '{wake_word}'")
                    
                    # Call callback
                    if self.on_wake_word:
                        self.on_wake_word(wake_word)
        
        except Exception as e:
            print(f"❌ Error in listen loop: {e}")
            self.is_listening = False
    
    def stop_listening(self):
        """Stop listening for wake words"""
        self.is_listening = False
        
        if self._listen_thread:
            self._listen_thread.join(timeout=2.0)
        
        print("🛑 Wake word detection stopped")
    
    def cleanup(self):
        """Clean up resources"""
        self.stop_listening()
        
        if self.audio_stream:
            self.audio_stream.stop_stream()
            self.audio_stream.close()
        
        if self.pa:
            self.pa.terminate()
        
        if self.porcupine:
            self.porcupine.delete()
        
        print("🧹 Wake word detector cleaned up")
    
    def __enter__(self):
        """Context manager entry"""
        self.initialize()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.cleanup()


class AsyncWakeWordDetector:
    """
    Async wrapper for wake word detection
    Better integration with asyncio-based applications
    """
    
    def __init__(self, config: Optional[WakeWordConfig] = None):
        """Initialize async wake word detector"""
        self.detector = WakeWordDetector(config)
        self.wake_word_queue = asyncio.Queue()
    
    async def start(self):
        """Start wake word detection"""
        # Start detector in thread
        loop = asyncio.get_event_loop()
        
        def callback(wake_word: str):
            # Put wake word in queue (thread-safe)
            asyncio.run_coroutine_threadsafe(
                self.wake_word_queue.put(wake_word),
                loop
            )
        
        await loop.run_in_executor(None, self.detector.start_listening, callback)
    
    async def wait_for_wake_word(self) -> str:
        """Wait for next wake word detection"""
        return await self.wake_word_queue.get()
    
    async def stop(self):
        """Stop wake word detection"""
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, self.detector.stop_listening)
    
    async def cleanup(self):
        """Clean up resources"""
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, self.detector.cleanup)


def list_audio_devices():
    """List available audio input devices"""
    pa = pyaudio.PyAudio()
    
    print("\n🎤 Available Audio Input Devices:")
    print("=" * 50)
    
    for i in range(pa.get_device_count()):
        info = pa.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:
            print(f"  [{i}] {info['name']}")
            print(f"      Rate: {int(info['defaultSampleRate'])} Hz")
            print(f"      Channels: {info['maxInputChannels']}")
            print()
    
    pa.terminate()


# Example usage and testing
if __name__ == "__main__":
    import time
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║       🎙️  JARVIS WAKE WORD DETECTOR 🎙️          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # List available audio devices
    list_audio_devices()
    
    # Test wake word detection
    print("🧪 Testing Wake Word Detection...")
    print("   Say 'JARVIS' to test activation")
    print("   Press Ctrl+C to stop\n")
    
    def on_activation(wake_word: str):
        print(f"\n✨ JARVIS ACTIVATED! ✨")
        print(f"   Wake word: '{wake_word}'")
        print(f"   Time: {time.strftime('%H:%M:%S')}\n")
    
    config = WakeWordConfig(
        wake_words=["jarvis"],
        sensitivity=0.7
    )
    
    detector = WakeWordDetector(config)
    
    try:
        detector.start_listening(on_activation)
        
        # Keep running
        while True:
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")
        detector.cleanup()
        print("✅ Done!")
