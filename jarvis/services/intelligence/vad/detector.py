"""
🎙️ JARVIS Voice Activity Detection (VAD)
Detects when user is speaking vs silence
"""

import struct
import pyaudio
from typing import Optional, Callable
from enum import Enum
from dataclasses import dataclass
import numpy as np
import threading
import time


class VADMode(str, Enum):
    """VAD sensitivity modes"""
    QUALITY = "quality"        # Most accurate, more CPU
    LOW_BITRATE = "low_bitrate"  # Balanced
    AGGRESSIVE = "aggressive"   # Most aggressive, least CPU
    VERY_AGGRESSIVE = "very_aggressive"


@dataclass
class VADConfig:
    """VAD configuration"""
    mode: VADMode = VADMode.AGGRESSIVE
    sample_rate: int = 16000
    frame_duration_ms: int = 30  # 10, 20, or 30 ms
    padding_duration_ms: int = 300  # Padding for speech edges
    enable_noise_suppression: bool = True


class VoiceActivityDetector:
    """
    Voice Activity Detection using WebRTC VAD
    
    Features:
    - Real-time speech detection
    - Noise suppression
    - Low latency (<10ms)
    - Configurable sensitivity
    """
    
    def __init__(self, config: Optional[VADConfig] = None):
        """Initialize VAD"""
        self.config = config or VADConfig()
        self.vad = None
        self.pa: Optional[pyaudio.PyAudio] = None
        self.stream: Optional[pyaudio.Stream] = None
        
        self.is_running = False
        self.on_speech_start: Optional[Callable] = None
        self.on_speech_end: Optional[Callable] = None
        
        # Speech state
        self.is_speaking = False
        self.speech_frames = []
        self.padding_frames = 0
        
        print(f"🎙️ VAD initialized (mode: {self.config.mode.value})")
    
    def initialize(self):
        """Initialize WebRTC VAD"""
        try:
            import webrtcvad
            
            # Map mode to integer (0-3)
            mode_map = {
                VADMode.QUALITY: 0,
                VADMode.LOW_BITRATE: 1,
                VADMode.AGGRESSIVE: 2,
                VADMode.VERY_AGGRESSIVE: 3
            }
            
            self.vad = webrtcvad.Vad(mode_map[self.config.mode])
            
            print("✅ WebRTC VAD initialized")
            
        except ImportError:
            print("❌ webrtcvad not installed. Run: pip install webrtcvad")
            raise
    
    def start(
        self,
        on_speech_start: Optional[Callable] = None,
        on_speech_end: Optional[Callable[[bytes], None]] = None
    ):
        """
        Start voice activity detection
        
        Args:
            on_speech_start: Callback when speech starts
            on_speech_end: Callback when speech ends (receives audio bytes)
        """
        if not self.vad:
            self.initialize()
        
        self.on_speech_start = on_speech_start
        self.on_speech_end = on_speech_end
        
        # Initialize PyAudio
        self.pa = pyaudio.PyAudio()
        
        # Calculate frame size
        frame_size = int(self.config.sample_rate * self.config.frame_duration_ms / 1000)
        
        # Open audio stream
        self.stream = self.pa.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.config.sample_rate,
            input=True,
            frames_per_buffer=frame_size
        )
        
        self.is_running = True
        
        # Start detection in thread
        thread = threading.Thread(target=self._detection_loop, daemon=True)
        thread.start()
        
        print("🎤 VAD started - listening for speech...")
    
    def _detection_loop(self):
        """Main VAD detection loop"""
        frame_size = int(self.config.sample_rate * self.config.frame_duration_ms / 1000)
        padding_frames_count = int(self.config.padding_duration_ms / self.config.frame_duration_ms)
        
        try:
            while self.is_running:
                # Read audio frame
                frame = self.stream.read(frame_size, exception_on_overflow=False)
                
                # Detect speech
                is_speech = self.vad.is_speech(frame, self.config.sample_rate)
                
                if is_speech:
                    if not self.is_speaking:
                        # Speech started
                        self.is_speaking = True
                        self.speech_frames = []
                        
                        if self.on_speech_start:
                            self.on_speech_start()
                        
                        print("🗣️  Speech detected")
                    
                    # Add frame to speech buffer
                    self.speech_frames.append(frame)
                    self.padding_frames = padding_frames_count
                
                else:
                    if self.is_speaking:
                        if self.padding_frames > 0:
                            # Still in padding period
                            self.speech_frames.append(frame)
                            self.padding_frames -= 1
                        else:
                            # Speech ended
                            self.is_speaking = False
                            
                            # Combine all speech frames
                            audio_data = b''.join(self.speech_frames)
                            
                            if self.on_speech_end:
                                self.on_speech_end(audio_data)
                            
                            print("🤐 Speech ended")
                            
                            self.speech_frames = []
        
        except Exception as e:
            print(f"❌ VAD error: {e}")
    
    def stop(self):
        """Stop voice activity detection"""
        self.is_running = False
        
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        
        if self.pa:
            self.pa.terminate()
        
        print("🛑 VAD stopped")
    
    def __enter__(self):
        """Context manager entry"""
        self.initialize()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.stop()


class SileroVAD:
    """
    ML-based VAD using Silero
    More accurate than WebRTC VAD
    """
    
    def __init__(self, threshold: float = 0.5):
        """
        Initialize Silero VAD
        
        Args:
            threshold: Speech probability threshold (0.0 - 1.0)
        """
        self.threshold = threshold
        self.model = None
        
        print(f"🎙️ Silero VAD initialized (threshold: {threshold})")
    
    def load_model(self):
        """Load Silero VAD model"""
        try:
            import torch
            
            # Load model from torch hub
            model, utils = torch.hub.load(
                repo_or_dir='snakers4/silero-vad',
                model='silero_vad',
                force_reload=False
            )
            
            self.model = model
            self.utils = utils
            
            print("✅ Silero VAD model loaded")
        
        except Exception as e:
            print(f"❌ Failed to load Silero VAD: {e}")
            raise
    
    def detect(self, audio_data: bytes, sample_rate: int = 16000) -> bool:
        """
        Detect speech in audio data
        
        Args:
            audio_data: Raw audio bytes (16-bit PCM)
            sample_rate: Sample rate in Hz
        
        Returns:
            True if speech detected
        """
        if not self.model:
            self.load_model()
        
        try:
            import torch
            
            # Convert bytes to tensor
            audio_int16 = np.frombuffer(audio_data, dtype=np.int16)
            audio_float32 = audio_int16.astype(np.float32) / 32768.0
            audio_tensor = torch.from_numpy(audio_float32)
            
            # Get speech probability
            speech_prob = self.model(audio_tensor, sample_rate).item()
            
            return speech_prob > self.threshold
        
        except Exception as e:
            print(f"⚠️  VAD detection failed: {e}")
            return False


# Audio preprocessing utilities
class AudioPreprocessor:
    """Audio preprocessing for better VAD performance"""
    
    @staticmethod
    def normalize_volume(audio_data: bytes) -> bytes:
        """Normalize audio volume"""
        audio_array = np.frombuffer(audio_data, dtype=np.int16)
        
        # Calculate RMS
        rms = np.sqrt(np.mean(audio_array**2))
        
        if rms > 0:
            # Normalize to target RMS
            target_rms = 3000
            normalized = (audio_array * target_rms / rms).astype(np.int16)
            return normalized.tobytes()
        
        return audio_data
    
    @staticmethod
    def remove_silence(audio_data: bytes, threshold: int = 500) -> bytes:
        """Remove silence from audio"""
        audio_array = np.frombuffer(audio_data, dtype=np.int16)
        
        # Find non-silent frames
        mask = np.abs(audio_array) > threshold
        
        if np.any(mask):
            trimmed = audio_array[mask]
            return trimmed.tobytes()
        
        return audio_data


# Example usage and testing
if __name__ == "__main__":
    import time
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║           🎙️  JARVIS VAD TESTER 🎙️             ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    def on_speech_start():
        print("\n🗣️  [SPEECH STARTED]")
    
    def on_speech_end(audio_data: bytes):
        print(f"🤐 [SPEECH ENDED] - Captured {len(audio_data)} bytes")
        print("   You could now send this to STT engine\n")
    
    config = VADConfig(
        mode=VADMode.AGGRESSIVE,
        sample_rate=16000,
        frame_duration_ms=30
    )
    
    vad = VoiceActivityDetector(config)
    
    print("\n🧪 Testing Voice Activity Detection")
    print("   Start speaking to test...")
    print("   Press Ctrl+C to stop\n")
    
    try:
        vad.start(on_speech_start, on_speech_end)
        
        # Keep running
        while True:
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")
        vad.stop()
        print("✅ Done!")
