"""
🔊 JARVIS Text-to-Speech Engine
Natural voice synthesis using ElevenLabs and local TTS
"""

import os
import asyncio
from typing import Optional, Literal, AsyncIterator
from enum import Enum
from dataclasses import dataclass
from pathlib import Path
import io


class TTSMode(str, Enum):
    """TTS operation modes"""
    CLOUD = "cloud"   # ElevenLabs (high quality)
    LOCAL = "local"   # Coqui TTS (offline)


@dataclass
class TTSConfig:
    """TTS configuration"""
    mode: TTSMode = TTSMode.CLOUD
    voice_id: str = "default"
    model_id: str = "eleven_monolingual_v1"
    stability: float = 0.5
    similarity_boost: float = 0.75
    enable_streaming: bool = True


class ElevenLabsTTS:
    """
    Cloud TTS using ElevenLabs
    Ultra-realistic voice synthesis
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        voice_id: str = "default",
        model_id: str = "eleven_monolingual_v1"
    ):
        """Initialize ElevenLabs TTS"""
        self.api_key = api_key or os.getenv("ELEVENLABS_API_KEY", "")
        self.voice_id = voice_id
        self.model_id = model_id
        
        if not self.api_key:
            print("⚠️  Warning: ELEVENLABS_API_KEY not set")
        
        print(f"🔊 ElevenLabs TTS initialized")
        print(f"   Voice: {voice_id}")
        print(f"   Model: {model_id}")
    
    async def synthesize(
        self,
        text: str,
        stability: float = 0.5,
        similarity_boost: float = 0.75,
        output_path: Optional[str] = None
    ) -> bytes:
        """
        Synthesize speech from text
        
        Args:
            text: Text to convert to speech
            stability: Voice stability (0.0 - 1.0)
            similarity_boost: Voice similarity (0.0 - 1.0)
            output_path: Optional path to save audio file
        
        Returns:
            Audio data as bytes
        """
        try:
            from elevenlabs import generate, save, Voice, VoiceSettings
            
            # Generate audio
            audio = generate(
                text=text,
                voice=Voice(
                    voice_id=self.voice_id,
                    settings=VoiceSettings(
                        stability=stability,
                        similarity_boost=similarity_boost
                    )
                ),
                model=self.model_id,
                api_key=self.api_key
            )
            
            # Convert generator to bytes if needed
            if hasattr(audio, '__iter__'):
                audio_bytes = b''.join(chunk for chunk in audio)
            else:
                audio_bytes = audio
            
            # Save to file if requested
            if output_path:
                with open(output_path, 'wb') as f:
                    f.write(audio_bytes)
                print(f"💾 Audio saved to: {output_path}")
            
            return audio_bytes
        
        except ImportError:
            print("❌ ElevenLabs not installed. Run: pip install elevenlabs")
            raise
        except Exception as e:
            print(f"❌ TTS synthesis failed: {e}")
            raise
    
    async def stream_synthesize(
        self,
        text: str,
        stability: float = 0.5,
        similarity_boost: float = 0.75
    ) -> AsyncIterator[bytes]:
        """
        Stream audio synthesis in real-time
        
        Args:
            text: Text to convert to speech
            stability: Voice stability
            similarity_boost: Voice similarity
        
        Yields:
            Audio chunks as bytes
        """
        try:
            from elevenlabs import generate, Voice, VoiceSettings
            
            # Generate streaming audio
            audio_stream = generate(
                text=text,
                voice=Voice(
                    voice_id=self.voice_id,
                    settings=VoiceSettings(
                        stability=stability,
                        similarity_boost=similarity_boost
                    )
                ),
                model=self.model_id,
                api_key=self.api_key,
                stream=True
            )
            
            # Yield audio chunks
            for chunk in audio_stream:
                yield chunk
        
        except Exception as e:
            print(f"❌ Streaming TTS failed: {e}")
            raise
    
    async def list_voices(self) -> list:
        """List available voices"""
        try:
            from elevenlabs import voices
            
            available_voices = voices(api_key=self.api_key)
            
            print("\n🎙️ Available ElevenLabs Voices:")
            print("=" * 50)
            for voice in available_voices:
                print(f"  {voice.name} - {voice.voice_id}")
            
            return available_voices
        
        except Exception as e:
            print(f"❌ Failed to list voices: {e}")
            return []


class CoquiTTS:
    """
    Local TTS using Coqui TTS
    Works offline, free to use
    """
    
    def __init__(self, model_name: str = "tts_models/en/ljspeech/tacotron2-DDC"):
        """Initialize Coqui TTS"""
        self.model_name = model_name
        self.tts = None
        
        print(f"🔊 Initializing Coqui TTS (model: {model_name})")
    
    def load_model(self):
        """Load Coqui TTS model"""
        try:
            from TTS.api import TTS
            
            print(f"📥 Loading Coqui model...")
            self.tts = TTS(model_name=self.model_name)
            print(f"✅ Coqui TTS model loaded")
        
        except ImportError:
            print("❌ Coqui TTS not installed. Run: pip install TTS")
            raise
        except Exception as e:
            print(f"❌ Failed to load Coqui model: {e}")
            raise
    
    async def synthesize(
        self,
        text: str,
        output_path: Optional[str] = None
    ) -> bytes:
        """
        Synthesize speech from text
        
        Args:
            text: Text to convert to speech
            output_path: Optional path to save audio file
        
        Returns:
            Audio data as bytes (or path if saved)
        """
        if not self.tts:
            self.load_model()
        
        try:
            # Generate temp file if no output path
            if not output_path:
                import tempfile
                fd, output_path = tempfile.mkstemp(suffix='.wav')
                os.close(fd)
                cleanup_temp = True
            else:
                cleanup_temp = False
            
            # Generate audio
            self.tts.tts_to_file(text=text, file_path=output_path)
            
            # Read audio data
            with open(output_path, 'rb') as f:
                audio_data = f.read()
            
            # Cleanup temp file if needed
            if cleanup_temp:
                os.unlink(output_path)
            
            return audio_data
        
        except Exception as e:
            print(f"❌ TTS synthesis failed: {e}")
            raise


class TTSEngine:
    """
    Unified TTS engine supporting multiple backends
    Automatically switches between cloud and local
    """
    
    def __init__(self, config: Optional[TTSConfig] = None):
        """Initialize TTS engine"""
        self.config = config or TTSConfig()
        
        # Initialize backends
        self.elevenlabs: Optional[ElevenLabsTTS] = None
        self.coqui: Optional[CoquiTTS] = None
        
        self._initialize_backends()
    
    def _initialize_backends(self):
        """Initialize TTS backends based on configuration"""
        if self.config.mode == TTSMode.CLOUD:
            self.elevenlabs = ElevenLabsTTS(
                voice_id=self.config.voice_id,
                model_id=self.config.model_id
            )
        elif self.config.mode == TTSMode.LOCAL:
            self.coqui = CoquiTTS()
    
    async def speak(
        self,
        text: str,
        output_path: Optional[str] = None,
        stream: bool = False
    ) -> bytes:
        """
        Convert text to speech
        
        Args:
            text: Text to speak
            output_path: Optional path to save audio
            stream: Enable streaming (cloud only)
        
        Returns:
            Audio data as bytes
        """
        if self.config.mode == TTSMode.CLOUD and self.elevenlabs:
            if stream and self.config.enable_streaming:
                print("🔊 Streaming TTS (ElevenLabs)...")
                # For streaming, return generator
                return self.elevenlabs.stream_synthesize(
                    text,
                    stability=self.config.stability,
                    similarity_boost=self.config.similarity_boost
                )
            else:
                print("🔊 Using ElevenLabs TTS...")
                return await self.elevenlabs.synthesize(
                    text,
                    stability=self.config.stability,
                    similarity_boost=self.config.similarity_boost,
                    output_path=output_path
                )
        
        elif self.config.mode == TTSMode.LOCAL and self.coqui:
            print("🔊 Using Coqui TTS (local)...")
            return await self.coqui.synthesize(text, output_path)
        
        else:
            raise ValueError(f"Invalid TTS configuration: {self.config.mode}")
    
    async def speak_stream(self, text: str) -> AsyncIterator[bytes]:
        """
        Stream TTS audio in real-time
        Only works with cloud TTS
        """
        if self.config.mode != TTSMode.CLOUD or not self.elevenlabs:
            raise ValueError("Streaming requires cloud TTS (ElevenLabs)")
        
        async for chunk in self.elevenlabs.stream_synthesize(
            text,
            stability=self.config.stability,
            similarity_boost=self.config.similarity_boost
        ):
            yield chunk


# JARVIS Voice Profiles
JARVIS_VOICES = {
    "professional": {
        "stability": 0.6,
        "similarity_boost": 0.8,
        "description": "Clear, professional, authoritative"
    },
    "friendly": {
        "stability": 0.5,
        "similarity_boost": 0.7,
        "description": "Warm, approachable, conversational"
    },
    "energetic": {
        "stability": 0.4,
        "similarity_boost": 0.6,
        "description": "Dynamic, enthusiastic, engaging"
    },
    "calm": {
        "stability": 0.7,
        "similarity_boost": 0.9,
        "description": "Soothing, steady, reassuring"
    }
}


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║         🔊 JARVIS TTS ENGINE TESTER 🔊          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_tts():
        # Test configuration
        config = TTSConfig(
            mode=TTSMode.CLOUD,  # Change to LOCAL for offline
            voice_id="default"
        )
        
        engine = TTSEngine(config)
        
        print("\n🧪 TTS Engine initialized")
        print(f"   Mode: {config.mode}")
        print(f"   Voice: {config.voice_id}\n")
        
        # Test phrases
        test_phrases = [
            "Good morning, sir. JARVIS is online and ready to assist.",
            "All systems operational. How may I be of service today?",
            "Initializing core intelligence protocols."
        ]
        
        print("📝 Test Phrases:")
        for i, phrase in enumerate(test_phrases, 1):
            print(f"   {i}. {phrase}")
        
        # You would test with actual synthesis:
        # audio = await engine.speak("Hello, I am JARVIS")
        # # Play or save audio
        
        print("\n✅ TTS Engine ready for use!")
        print("\n💡 To synthesize speech:")
        print("   audio = await engine.speak('Your text here')")
        print("   # Save to file:")
        print("   audio = await engine.speak('Text', output_path='speech.wav')")
    
    asyncio.run(test_tts())
