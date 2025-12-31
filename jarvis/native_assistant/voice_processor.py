"""
Voice Processing Pipeline
Real-time voice capture → Speech-to-Text → Gemini AI → Text-to-Speech
Streams audio to/from Gemini for natural conversation
"""

import pyaudio
import wave
import threading
import queue
import time
from pathlib import Path
import os
import sys
import subprocess

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from google import genai
from google.genai import types
import speech_recognition as sr
import pyttsx3
import logging

# Import service integration
try:
    from service_integration import ServiceIntegration
except ImportError:
    ServiceIntegration = None

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import UI
try:
    from jarvis_ui import JarvisUI
    HAS_UI = True
except ImportError:
    HAS_UI = False
    logger.warning("⚠️ UI not available - install tkinter")


class VoiceProcessor:
    """
    Real-time voice processing pipeline with UI integration
    1. Capture user voice
    2. Convert to text (Speech Recognition)
    3. Process with Gemini AI
    4. Speak response (Text-to-Speech)
    5. Show visual feedback in UI overlay (PIP mode)
    """
    
    def __init__(self, gemini_api_key=None, enable_ui=True):
        """Initialize voice processor with optional UI"""
        
        # UI integration
        self.enable_ui = enable_ui and HAS_UI
        self.ui = None
        self.ui_ready = False
        
        # Get API key
        if not gemini_api_key:
            gemini_api_key = os.getenv('GEMINI_API_KEY')
        
        if not gemini_api_key:
            raise ValueError("GEMINI_API_KEY not found")
        
        # Initialize Gemini
        logger.info("🤖 Initializing Gemini AI...")
        self.client = genai.Client(api_key=gemini_api_key)
        self.model_id = "gemini-2.0-flash-exp"
        
        # Initialize Speech Recognition
        logger.info("🎤 Initializing Speech Recognition...")
        self.recognizer = sr.Recognizer()
        
        # Configure recognizer for better sensitivity
        self.recognizer.energy_threshold = 200  # More sensitive
        self.recognizer.dynamic_energy_threshold = True  # Auto-adjust
        self.recognizer.pause_threshold = 0.8  # Seconds of silence to register as end
        
        # Use Microphone Array (device index 1) - tested and working
        logger.info("🎤 Using Microphone Array (Intel Smart Sound)")
        self.microphone = sr.Microphone(device_index=1)
        
        # Adjust for ambient noise with longer duration
        with self.microphone as source:
            logger.info("📊 Calibrating microphone (please be quiet for 2 seconds)...")
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
            logger.info(f"✅ Energy threshold set to: {self.recognizer.energy_threshold}")
            logger.info(f"💡 Microphone ready - SPEAK LOUDLY and CLEARLY")
        
        # Initialize Text-to-Speech
        logger.info("🗣️ Initializing Text-to-Speech...")
        # Don't initialize engine here - create fresh one in each thread
        self.tts_rate = 175
        self.tts_volume = 0.9
        self.tts_lock = threading.Lock()  # Prevent overlapping speech
        
        # Conversation context
        self.conversation_history = []
        
        # Service integration
        self.service_integration = None
        if ServiceIntegration:
            try:
                self.service_integration = ServiceIntegration()
                logger.info("✅ Service integration loaded")
            except Exception as e:
                logger.warning(f"⚠️ Service integration failed: {e}")
        
        # Service integration
        self.service_integration = None
        if ServiceIntegration:
            try:
                self.service_integration = ServiceIntegration()
                logger.info("✅ Service integration loaded")
            except Exception as e:
                logger.warning(f"⚠️ Service integration failed: {e}")
        
        # Initialize UI if enabled
        if self.enable_ui:
            try:
                logger.info("🎨 Initializing UI overlay (PIP mode)...")
                self.ui = JarvisUI()
                self.ui_ready = True
                logger.info("✅ UI overlay ready - Picture-in-Picture mode active")
            except Exception as e:
                logger.warning(f"⚠️ UI initialization failed: {e}")
                self.enable_ui = False
        
        logger.info("✅ Voice processor ready")
    
    def listen(self, timeout=5, phrase_time_limit=10):
        """
        Listen for user voice input
        
        Args:
            timeout: Maximum time to wait for speech to start (5 seconds)
            phrase_time_limit: Maximum time for a single phrase
            
        Returns:
            str: Transcribed text or None if failed
        """
        logger.info("🎤 Listening for your command...")
        
        # Update UI to listening state
        if self.ui_ready:
            try:
                self.ui.set_listening()
                self.ui.update_ui()
            except:
                pass  # Ignore if called from wrong thread
        
        try:
            with self.microphone as source:
                # Quick ambient adjustment
                logger.info("🔧 Adjusting for noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
                
                # Show energy threshold
                logger.info(f"📊 Energy: {self.recognizer.energy_threshold}")
                logger.info("🎤 SPEAK NOW!")
                
                # Listen for audio with timeout
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
            
            logger.info("🔄 Converting speech to text...")
            
            # Convert to text using Google Speech Recognition
            text = self.recognizer.recognize_google(audio)
            logger.info(f"✅ Heard: '{text}'")
            
            # Update UI with command
            if self.ui_ready:
                try:
                    self.ui.set_processing(text)
                    self.ui.update_ui()
                except:
                    pass  # Ignore if called from wrong thread
            
            return text
            
        except sr.WaitTimeoutError:
            logger.warning("⏱️ TIMEOUT - No speech detected!")
            logger.info("💡 Speak louder or check microphone")
            return None
        except sr.UnknownValueError:
            logger.warning("❓ Could not understand audio")
            logger.info("💡 Speak clearer and closer to mic")
            return None
        except sr.RequestError as e:
            logger.error(f"❌ Speech recognition error: {e}")
            return None
        except Exception as e:
            logger.error(f"❌ Error listening: {e}")
            return None
    
    def process_with_gemini(self, user_input, conversation_history=None):
        """
        Process user input with Gemini AI
        First checks if it's a service command, then uses Gemini for general queries
        
        Args:
            user_input: User's text input
            conversation_history: Optional list of recent conversation for context
            
        Returns:
            str: AI response
        """
        logger.info("🧠 Processing with Gemini AI...")
        
        try:
            # FIRST: Try to execute as service command
            if self.service_integration:
                logger.info("🔍 Checking if this is a system command...")
                service_result = self.service_integration.execute_command(user_input)
                if service_result and service_result.get('success'):
                    logger.info(f"✅ Command executed: {service_result.get('message', 'Done')}")
                    return service_result.get('message', 'Done, sir.')
            
            # SECOND: Use Gemini AI for general queries and conversation
            # Build context-aware prompt
            if conversation_history and len(conversation_history) > 1:
                context = "\n".join(conversation_history)
                system_prompt = f"""You are JARVIS from Iron Man - an advanced AI assistant.

Recent conversation:
{context}

Current request: {user_input}

Respond as JARVIS:
- Be helpful and concise (2-3 sentences max)
- Remember conversation context
- Be professional yet personable
- If command executed, acknowledge briefly

Your response (JUST your response, nothing else):"""
            else:
                system_prompt = f"""You are JARVIS from Iron Man - an advanced AI assistant.

User: {user_input}

Respond as JARVIS:
- Be helpful and concise (2-3 sentences max)
- Be professional yet personable

Your response (JUST your response, nothing else):"""
            
            # Generate response
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=system_prompt
            )
            
            ai_response = response.text.strip()
            
            logger.info(f"✅ Gemini: '{ai_response}'")
            
            # Update UI with response
            if self.ui_ready:
                try:
                    self.ui.set_speaking(ai_response)
                    self.ui.update_ui()
                except:
                    pass  # Ignore if called from wrong thread
            
            return ai_response
            
        except Exception as e:
            logger.error(f"❌ Gemini error: {e}")
            return "I apologize, but I encountered an error processing your request."
    
    def speak(self, text):
        """
        Speak text using Windows PowerShell TTS (thread-safe, no overlapping)
        Uses lock to ensure only ONE speech at a time
        
        Args:
            text: Text to speak
        """
        # Acquire lock - only ONE speak() at a time
        with self.tts_lock:
            logger.info(f"🗣️ Speaking: '{text}'")
            
            try:
                # Escape single quotes for PowerShell
                safe_text = text.replace("'", "''")
                
                # Use Windows PowerShell Speech (synchronous, wait for completion)
                ps_command = f"""
                Add-Type -AssemblyName System.Speech
                $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
                $speak.Rate = 1
                $speak.Volume = 100
                $speak.Speak('{safe_text}')
                """
                
                # Run PowerShell and WAIT for it to complete
                result = subprocess.run(
                    ['powershell', '-Command', ps_command],
                    capture_output=True,
                    timeout=30,  # Max 30 seconds for speech
                    creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
                )
                
                logger.info("✅ Speech complete")
                
            except subprocess.TimeoutExpired:
                logger.warning("⚠️ Speech timeout")
            except Exception as e:
                logger.error(f"❌ TTS error: {e}")
    
    def process_voice_command(self, callback_ui=None):
        """
        Complete voice processing pipeline:
        1. Listen for user input (5 second timeout)
        2. Process with Gemini
        3. Speak response
        4. Mic turns off automatically
        
        Args:
            callback_ui: Optional callback to update UI state
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Listen for user input (5 second timeout)
            user_input = self.listen(timeout=5, phrase_time_limit=10)
            
            if not user_input:
                logger.info("💤 Mic turned off - say 'Hey Jarvis' to activate again")
                return False
            
            # Process with Gemini
            response = self.process_with_gemini(user_input)
            
            # Speak response
            self.speak(response)
            
            # Mic is now off - waiting for next "Hey Jarvis"
            logger.info("💤 Command complete - mic off (say 'Hey Jarvis' to activate)")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Error in voice pipeline: {e}")
            logger.info("💤 Mic turned off due to error")
            return False
    
    def conversation_loop(self):
        """
        🎯 CONTINUOUS CONVERSATION MODE 🎯
        
        After "Hey Jarvis", keeps mic active for natural back-and-forth conversation.
        You can keep talking without saying "Hey Jarvis" again!
        
        Features:
        - Remembers conversation context
        - Asks follow-up questions
        - Suggests ideas proactively
        - Natural conversation flow
        - Visual feedback in PIP UI overlay
        
        Exit by saying: "goodbye", "that's all", "bye", etc.
        """
        logger.info("\n" + "="*60)
        logger.info("💬 CONVERSATION MODE ACTIVE")
        logger.info("💡 Keep talking! Say 'goodbye' or 'that's all' to exit")
        logger.info("="*60 + "\n")
        
        # Update UI to active state
        if self.ui_ready:
            try:
                self.ui.set_active()
                self.ui.update_ui()
            except:
                pass  # Ignore if called from wrong thread
        
        # Greet the user
        logger.info("🗣️ JARVIS: 'Yes sir, how may I assist you?'")
        self.speak("Yes sir, how may I assist you?")
        logger.info("✅ Greeting complete - Starting conversation loop\n")
        
        conversation_history = []
        
        while True:
            try:
                # Listen for user input (20 second timeout for conversation)
                logger.info("\n" + "="*60)
                logger.info("🎤 READY TO LISTEN - Speak your command now!")
                logger.info("💡 Timeout: 20 seconds | Say 'goodbye' to exit")
                logger.info("="*60 + "\n")
                
                user_input = self.listen(timeout=20, phrase_time_limit=15)
                
                if not user_input:
                    logger.info("⏱️ No response for 20 seconds...")
                    self.speak("I'm still here, sir. What would you like?")
                    
                    # Give one more chance
                    logger.info("🎤 Last chance - listening...")
                    user_input = self.listen(timeout=10, phrase_time_limit=10)
                    
                    if not user_input:
                        logger.info("💤 Ending conversation - no response")
                        self.speak("Alright, I'll be listening for 'Hey Jarvis' when you need me.")
                        break
                
                # Skip empty or unclear input
                if not user_input or len(user_input.strip()) < 2:
                    logger.info("⚠️ Input too short or unclear, trying again...")
                    continue
                
                logger.info(f"💬 You said: '{user_input}'")
                
                # Check for exit phrases
                exit_phrases = [
                    'goodbye', 'that\'s all', 'thank you jarvis', 
                    'bye', 'exit', 'stop listening', 'that is all',
                    'thanks jarvis', 'done', 'finish', 'end conversation'
                ]
                
                if any(phrase in user_input.lower() for phrase in exit_phrases):
                    logger.info("👋 User ended conversation")
                    self.speak("My pleasure, sir. I'll be listening for 'Hey Jarvis'.")
                    break
                
                # Build conversation history for context
                conversation_history.append(f"User: {user_input}")
                
                # Process with Gemini (pass simple input, not pre-built prompt)
                response = self.process_with_gemini(user_input, conversation_history=conversation_history[-6:])
                
                # Add to history
                conversation_history.append(f"JARVIS: {response}")
                
                # Speak response
                self.speak(response)
                
                logger.info("="*60)
                logger.info("✅ Response complete - Ready for next input")
                logger.info("💡 Keep talking or say 'goodbye' to exit")
                logger.info("="*60)
                
            except KeyboardInterrupt:
                logger.info("\n⚠️ Conversation interrupted by user")
                self.speak("Understood. I'll be listening for 'Hey Jarvis'.")
                break
                
            except Exception as e:
                logger.error(f"❌ Error in conversation: {e}")
                self.speak("Sorry sir, I had a technical issue. Please continue.")
                time.sleep(0.5)
        
        logger.info("\n" + "="*60)
        logger.info("💤 Conversation ended - Mic OFF")
        logger.info("✅ Say 'Hey Jarvis' to start a new conversation")
        logger.info("="*60 + "\n")
        
        # Update UI to idle state
        if self.ui_ready:
            try:
                self.ui.set_idle()
                self.ui.update_ui()
            except:
                pass  # Ignore if called from wrong thread
        
        return True
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info("🗑️ Conversation history cleared")


# Test function
if __name__ == "__main__":
    print("="*60)
    print("  JARVIS Voice Processor - Test Mode")
    print("="*60)
    
    processor = VoiceProcessor()
    
    print("\n💡 Speak after the beep...")
    print("   Say something like: 'What's the weather today?'\n")
    
    # Test one interaction
    success = processor.process_voice_command()
    
    if success:
        print("\n✅ Voice processing test successful!")
    else:
        print("\n❌ Voice processing test failed")
