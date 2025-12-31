"""
🎤 JARVIS Speech-to-Text Engine
Converts speech to text using Whisper (local) and Deepgram (cloud)
"""

import os
import asyncio
from typing import Optional, AsyncIterator, Literal
from enum import Enum
from dataclasses import dataclass
from pathlib import Path


class STTMode(str, Enum):
    """STT operation modes"""
    LOCAL = "local"      # Whisper (offline)
    CLOUD = "cloud"      # Deepgram (online)
    HYBRID = "hybrid"    # Auto-switch based on internet


@dataclass
class STTConfig:
    """STT configuration"""
    mode: STTMode = STTMode.HYBRID
    whisper_model: str = "base"  # tiny, base, small, medium, large
    language: str = "en"
    enable_timestamps: bool = True
    enable_vad: bool = True  # Voice Activity Detection


class WhisperSTT:
    """
    Local speech recognition using OpenAI Whisper
    Works offline, more private
    """
    
    def __init__(self, model_name: str = "base", language: str = "en"):
        """Initialize Whisper STT"""
        self.model_name = model_name
        self.language = language
        self.model = None
        
        print(f"🎤 Initializing Whisper STT (model: {model_name})")
    
    def load_model(self):
        """Load Whisper model"""
        try:
            import whisper
            
            print(f"📥 Loading Whisper model '{self.model_name}'...")
            self.model = whisper.load_model(self.model_name)
            print(f"✅ Whisper model loaded")
            
        except ImportError:
            print("❌ Whisper not installed. Run: pip install openai-whisper")
            raise
        except Exception as e:
            print(f"❌ Failed to load Whisper model: {e}")
            raise
    
    def transcribe(self, audio_path: str, **kwargs) -> dict:
        """
        Transcribe audio file
        
        Args:
            audio_path: Path to audio file
            **kwargs: Additional Whisper options
        
        Returns:
            dict with 'text', 'segments', 'language'
        """
        if not self.model:
            self.load_model()
        
        try:
            result = self.model.transcribe(
                audio_path,
                language=self.language,
                **kwargs
            )
            
            return {
                'text': result['text'].strip(),
                'language': result.get('language', self.language),
                'segments': result.get('segments', [])
            }
        
        except Exception as e:
            print(f"❌ Transcription failed: {e}")
            raise
    
    async def transcribe_async(self, audio_path: str, **kwargs) -> dict:
        """Async transcription"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None,
            self.transcribe,
            audio_path,
            kwargs
        )


class DeepgramSTT:
    """
    Cloud speech recognition using Deepgram
    Fast, accurate, supports streaming
    """
    
    def __init__(self, api_key: Optional[str] = None, language: str = "en"):
        """Initialize Deepgram STT"""
        self.api_key = api_key or os.getenv("DEEPGRAM_API_KEY", "")
        self.language = language
        
        if not self.api_key:
            print("⚠️  Warning: DEEPGRAM_API_KEY not set")
        
        print(f"☁️  Deepgram STT initialized (language: {language})")
    
    async def transcribe(
        self,
        audio_path: str,
        model: str = "nova-2",
        **kwargs
    ) -> dict:
        """
        Transcribe audio file using Deepgram
        
        Args:
            audio_path: Path to audio file
            model: Deepgram model (nova-2, enhanced, base)
            **kwargs: Additional Deepgram options
        
        Returns:
            dict with 'text', 'confidence', 'words'
        """
        try:
            from deepgram import Deepgram
            
            dg_client = Deepgram(self.api_key)
            
            # Read audio file
            with open(audio_path, 'rb') as audio:
                source = {'buffer': audio, 'mimetype': 'audio/wav'}
                
                response = await dg_client.transcription.prerecorded(
                    source,
                    {
                        'model': model,
                        'language': self.language,
                        'punctuate': True,
                        'diarize': False,
                        **kwargs
                    }
                )
            
            # Extract transcript
            transcript = response['results']['channels'][0]['alternatives'][0]
            
            return {
                'text': transcript['transcript'],
                'confidence': transcript.get('confidence', 0.0),
                'words': transcript.get('words', [])
            }
        
        except ImportError:
            print("❌ Deepgram SDK not installed. Run: pip install deepgram-sdk")
            raise
        except Exception as e:
            print(f"❌ Deepgram transcription failed: {e}")
            raise
    
    async def stream_transcribe(
        self,
        audio_stream: AsyncIterator[bytes]
    ) -> AsyncIterator[str]:
        """
        Real-time streaming transcription
        
        Args:
            audio_stream: Async iterator yielding audio chunks
        
        Yields:
            Transcribed text chunks
        """
        try:
            from deepgram import Deepgram
            
            dg_client = Deepgram(self.api_key)
            
            # Create websocket connection
            deepgram_socket = await dg_client.transcription.live({
                'punctuate': True,
                'interim_results': True,
                'language': self.language
            })
            
            # Handle transcription results
            async def handle_results():
                async for result in deepgram_socket.results():
                    if result.is_final:
                        transcript = result.channel.alternatives[0].transcript
                        if transcript:
                            yield transcript
            
            # Send audio and receive transcripts
            async for audio_chunk in audio_stream:
                deepgram_socket.send(audio_chunk)
            
            # Signal end of stream
            await deepgram_socket.finish()
            
            # Yield remaining results
            async for text in handle_results():
                yield text
        
        except Exception as e:
            print(f"❌ Streaming transcription failed: {e}")
            raise


class STTEngine:
    """
    Unified STT engine supporting multiple backends
    Automatically switches between local and cloud based on configuration
    """
    
    def __init__(self, config: Optional[STTConfig] = None):
        """Initialize STT engine"""
        self.config = config or STTConfig()
        
        # Initialize backends
        self.whisper: Optional[WhisperSTT] = None
        self.deepgram: Optional[DeepgramSTT] = None
        
        self._initialize_backends()
    
    def _initialize_backends(self):
        """Initialize STT backends based on configuration"""
        if self.config.mode in (STTMode.LOCAL, STTMode.HYBRID):
            self.whisper = WhisperSTT(
                model_name=self.config.whisper_model,
                language=self.config.language
            )
        
        if self.config.mode in (STTMode.CLOUD, STTMode.HYBRID):
            self.deepgram = DeepgramSTT(language=self.config.language)
    
    async def transcribe(
        self,
        audio_path: str,
        prefer_cloud: bool = False
    ) -> dict:
        """
        Transcribe audio file
        
        Args:
            audio_path: Path to audio file
            prefer_cloud: Prefer cloud STT even in hybrid mode
        
        Returns:
            dict with transcription results
        """
        # Choose backend
        if self.config.mode == STTMode.LOCAL or (
            self.config.mode == STTMode.HYBRID and not prefer_cloud
        ):
            print("🎤 Using Whisper (local)")
            return await self.whisper.transcribe_async(audio_path)
        
        elif self.config.mode == STTMode.CLOUD or prefer_cloud:
            print("☁️  Using Deepgram (cloud)")
            return await self.deepgram.transcribe(audio_path)
        
        else:
            # Hybrid mode - try cloud first, fallback to local
            try:
                print("☁️  Trying Deepgram (cloud)...")
                return await self.deepgram.transcribe(audio_path)
            except Exception as e:
                print(f"⚠️  Cloud STT failed, falling back to local: {e}")
                return await self.whisper.transcribe_async(audio_path)
    
    async def transcribe_stream(
        self,
        audio_stream: AsyncIterator[bytes]
    ) -> AsyncIterator[str]:
        """
        Real-time streaming transcription
        Only supported with cloud STT (Deepgram)
        """
        if not self.deepgram:
            raise ValueError("Streaming requires cloud STT (Deepgram)")
        
        async for text in self.deepgram.stream_transcribe(audio_stream):
            yield text


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║         🎤 JARVIS STT ENGINE TESTER 🎤          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_stt():
        # Test configuration
        config = STTConfig(
            mode=STTMode.LOCAL,
            whisper_model="tiny",  # Fast for testing
            language="en"
        )
        
        engine = STTEngine(config)
        
        print("\n🧪 STT Engine initialized")
        print(f"   Mode: {config.mode}")
        print(f"   Model: {config.whisper_model}")
        print(f"   Language: {config.language}\n")
        
        # You would test with an actual audio file:
        # result = await engine.transcribe("test_audio.wav")
        # print(f"📝 Transcription: {result['text']}")
        
        print("✅ STT Engine ready for use!")
        print("\n💡 To test with real audio:")
        print("   result = await engine.transcribe('your_audio.wav')")
        print("   print(result['text'])")
    
    asyncio.run(test_stt())
