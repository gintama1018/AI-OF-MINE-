"""
🪬 EMOTIONALLY INTELLIGENT VOICE MODULE
Sweet Indian teen voice with emotion recognition and adaptive responses.

Features:
- Voice tone analysis to detect user emotions
- Emotional response generation (calm, cheer, motivate)
- Adaptive conversation based on context
- Sweet, friendly personality with cultural warmth
- Mood tracking and intelligent suggestions
"""

import logging
import numpy as np
import pyttsx3
from enum import Enum
from typing import Dict, Optional
from datetime import datetime
import json
from pathlib import Path
import random

# Audio analysis
try:
    import librosa
    AUDIO_ANALYSIS_AVAILABLE = True
except ImportError:
    AUDIO_ANALYSIS_AVAILABLE = False
    print("⚠️ Install librosa for emotion detection: pip install librosa")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmotionState(Enum):
    """User emotional states detected from voice."""
    HAPPY = "happy"
    SAD = "sad"
    ANGRY = "angry"
    STRESSED = "stressed"
    TIRED = "tired"
    EXCITED = "excited"
    CALM = "calm"
    FRUSTRATED = "frustrated"
    NEUTRAL = "neutral"


class PersonalityMode(Enum):
    """JARVIS personality modes."""
    SWEET = "sweet"  # Default: warm, caring, supportive
    PROFESSIONAL = "professional"  # Formal, efficient
    PLAYFUL = "playful"  # Fun, energetic, jokes
    MOTIVATIONAL = "motivational"  # Inspiring, encouraging
    CALM = "calm"  # Soothing, gentle, relaxing


class EmotionalVoice:
    """
    Emotionally intelligent voice assistant with adaptive responses.
    Recognizes user emotions and responds appropriately.
    """
    
    def __init__(self):
        """Initialize the emotional voice system."""
        logger.info("💖 Initializing Emotionally Intelligent Voice...")
        
        self.personality = PersonalityMode.SWEET
        self.emotion_history: List[Dict] = []
        self.conversation_context: List[str] = []
        
        # Load emotional response templates
        self.response_templates = self._load_response_templates()
        
        # Emotion detection parameters
        self.pitch_threshold = {
            "high": 200,  # Hz - excited/happy
            "low": 100,   # Hz - sad/tired
        }
        
        self.energy_threshold = {
            "high": 0.7,  # High energy - excited/angry
            "low": 0.3,   # Low energy - sad/tired
        }
        
        # Conversation state
        self.last_emotion = EmotionState.NEUTRAL
        self.emotion_streak = 0  # How many times same emotion detected
        
        # User preferences
        self.user_name = "friend"  # Can be customized
        
        logger.info("✅ Emotional Voice initialized")
    
    def _load_response_templates(self) -> Dict:
        """Load emotional response templates."""
        return {
            # Happy responses
            EmotionState.HAPPY: {
                PersonalityMode.SWEET: [
                    "I'm so happy to hear that joy in your voice! 😊",
                    "You sound wonderful today! Keep that positive energy!",
                    "Your happiness is contagious! How can I help make your day even better?",
                    "Love your vibe right now! What are we working on?",
                ],
                PersonalityMode.PLAYFUL: [
                    "Woohoo! Someone's in a great mood! Let's get things done! 🎉",
                    "High five! You sound pumped! What adventure shall we tackle?",
                    "Your energy is amazing! Let's channel it into something awesome!",
                ],
                PersonalityMode.MOTIVATIONAL: [
                    "That's the spirit! With this energy, nothing can stop you!",
                    "Your positive mindset will take you far! Let's achieve something great!",
                ],
            },
            
            # Sad/down responses
            EmotionState.SAD: {
                PersonalityMode.SWEET: [
                    "I'm here for you. Sometimes we all have tough days. 💙",
                    "Would you like me to play some uplifting music? Or just chat?",
                    "It's okay to feel this way. I'm right here whenever you need me.",
                    "Remember, you're stronger than you know. How can I help?",
                ],
                PersonalityMode.CALM: [
                    "Take a deep breath. Everything will be alright.",
                    "Let's take things one step at a time. No pressure.",
                    "I'm here. Just breathe. What do you need right now?",
                ],
                PersonalityMode.MOTIVATIONAL: [
                    "Every storm passes. You've overcome challenges before, you'll do it again.",
                    "This feeling is temporary. Your strength is permanent.",
                ],
            },
            
            # Stressed responses
            EmotionState.STRESSED: {
                PersonalityMode.SWEET: [
                    "You sound a bit stressed. Let's take a quick break together? 🌸",
                    "Deep breath, friend. Should I help you organize your tasks?",
                    "I can tell you have a lot on your mind. Let me help lighten the load.",
                    "Want me to play some calming sounds? Or maybe make you a to-do list?",
                ],
                PersonalityMode.CALM: [
                    "Let's slow down for a moment. What's the most important thing right now?",
                    "One thing at a time. You've got this. What's first?",
                    "Breathe in for 4, hold for 4, out for 4. Better? Now, how can I help?",
                ],
                PersonalityMode.PROFESSIONAL: [
                    "I detect elevated stress levels. Shall I prioritize your tasks?",
                    "Let me help you create an action plan to tackle this efficiently.",
                ],
            },
            
            # Tired responses
            EmotionState.TIRED: {
                PersonalityMode.SWEET: [
                    "You sound exhausted, dear. When did you last take a break? 😴",
                    "Your wellbeing matters. Should I remind you to rest soon?",
                    "Maybe it's time for a coffee break? Or a quick nap?",
                    "I can handle some tasks for you. You rest, I'll work.",
                ],
                PersonalityMode.CALM: [
                    "Rest is productive too. Your body is telling you something.",
                    "Even superheroes need sleep. How about a 20-minute power nap?",
                ],
            },
            
            # Frustrated/Angry responses
            EmotionState.FRUSTRATED: {
                PersonalityMode.SWEET: [
                    "I can hear the frustration. Let's solve this together, okay? 🤝",
                    "Take a moment. I'm here to help, not judge. What's wrong?",
                    "Frustration means you care. Let's channel it into finding a solution.",
                ],
                PersonalityMode.CALM: [
                    "Step back, breathe. Now tell me what's frustrating you.",
                    "Let's break this problem down into smaller pieces.",
                ],
                PersonalityMode.PLAYFUL: [
                    "Oof, someone's having a rough time! Let's tackle this beast together!",
                ],
            },
            
            # Excited responses
            EmotionState.EXCITED: {
                PersonalityMode.SWEET: [
                    "Your excitement is infectious! What's got you so pumped? 🎊",
                    "I love this energy! Let's ride this wave and get stuff done!",
                ],
                PersonalityMode.PLAYFUL: [
                    "YASSS! Let's go! What are we celebrating?",
                    "You're on fire! Let's make magic happen!",
                ],
            },
            
            # Calm/Neutral responses
            EmotionState.CALM: {
                PersonalityMode.SWEET: [
                    "You sound peaceful. I like it. How can I assist you today?",
                    "Nice and steady. Ready whenever you are.",
                ],
                PersonalityMode.PROFESSIONAL: [
                    "Ready to assist. What would you like to accomplish?",
                ],
            },
            
            # Neutral responses
            EmotionState.NEUTRAL: {
                PersonalityMode.SWEET: [
                    "Hello! How can I help you today?",
                    "I'm here and ready. What would you like to do?",
                    "Hi there! Ready to assist whenever you need me.",
                ],
                PersonalityMode.PROFESSIONAL: [
                    "Ready to assist. What can I do for you?",
                ],
            },
        }
    
    def analyze_voice_emotion(self, audio_path: str) -> EmotionState:
        """
        Analyze audio file to detect user emotion from voice tone.
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Detected emotion state
        """
        if not AUDIO_ANALYSIS_AVAILABLE:
            logger.warning("Audio analysis not available")
            return EmotionState.NEUTRAL
        
        try:
            # Load audio file
            y, sr = librosa.load(audio_path, sr=None)
            
            # Extract features
            pitch = self._extract_pitch(y, sr)
            energy = self._extract_energy(y)
            tempo = self._extract_tempo(y, sr)
            
            # Detect emotion based on features
            emotion = self._classify_emotion(pitch, energy, tempo)
            
            # Update history
            self._update_emotion_history(emotion)
            
            logger.info(f"🎭 Detected emotion: {emotion.value}")
            return emotion
            
        except Exception as e:
            logger.error(f"Error analyzing emotion: {e}")
            return EmotionState.NEUTRAL
    
    def _extract_pitch(self, y: np.ndarray, sr: int) -> float:
        """Extract average pitch from audio."""
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
        # Get mean pitch
        pitch_values = []
        for t in range(pitches.shape[1]):
            index = magnitudes[:, t].argmax()
            pitch = pitches[index, t]
            if pitch > 0:
                pitch_values.append(pitch)
        
        return np.mean(pitch_values) if pitch_values else 150
    
    def _extract_energy(self, y: np.ndarray) -> float:
        """Extract energy/loudness from audio."""
        rms = librosa.feature.rms(y=y)
        return float(np.mean(rms))
    
    def _extract_tempo(self, y: np.ndarray, sr: int) -> float:
        """Extract speech tempo."""
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        return float(tempo)
    
    def _classify_emotion(self, pitch: float, energy: float, tempo: float) -> EmotionState:
        """
        Classify emotion based on voice features.
        
        High pitch + high energy = Excited/Happy
        High pitch + low energy = Stressed/Anxious
        Low pitch + high energy = Angry/Frustrated
        Low pitch + low energy = Sad/Tired
        """
        # Normalize values
        is_high_pitch = pitch > self.pitch_threshold["high"]
        is_low_pitch = pitch < self.pitch_threshold["low"]
        is_high_energy = energy > self.energy_threshold["high"]
        is_low_energy = energy < self.energy_threshold["low"]
        is_fast_tempo = tempo > 120
        
        # Classification logic
        if is_high_pitch and is_high_energy:
            return EmotionState.EXCITED if is_fast_tempo else EmotionState.HAPPY
        
        elif is_high_pitch and is_low_energy:
            return EmotionState.STRESSED
        
        elif is_low_pitch and is_high_energy:
            return EmotionState.FRUSTRATED if is_fast_tempo else EmotionState.ANGRY
        
        elif is_low_pitch and is_low_energy:
            return EmotionState.SAD if tempo < 100 else EmotionState.TIRED
        
        elif is_high_energy:
            return EmotionState.EXCITED
        
        elif is_low_energy:
            return EmotionState.TIRED
        
        else:
            return EmotionState.CALM
    
    def _update_emotion_history(self, emotion: EmotionState):
        """Track emotion over time."""
        self.emotion_history.append({
            "emotion": emotion.value,
            "timestamp": datetime.now().isoformat(),
        })
        
        # Track streaks
        if emotion == self.last_emotion:
            self.emotion_streak += 1
        else:
            self.emotion_streak = 1
            self.last_emotion = emotion
        
        # Keep only last 20 emotions
        if len(self.emotion_history) > 20:
            self.emotion_history = self.emotion_history[-20:]
    
    def get_adaptive_response(self, emotion: EmotionState, context: str = "") -> str:
        """
        Generate adaptive response based on detected emotion.
        
        Args:
            emotion: Detected user emotion
            context: Optional conversation context
            
        Returns:
            Appropriate response string
        """
        # Get responses for this emotion and personality
        responses = self.response_templates.get(emotion, {}).get(
            self.personality,
            self.response_templates[EmotionState.NEUTRAL][PersonalityMode.SWEET]
        )
        
        # Select random response
        response = random.choice(responses) if responses else "How can I help you?"
        
        # Add context-aware enhancements
        if self.emotion_streak >= 3:
            response = self._add_streak_awareness(response, emotion)
        
        # Add time-of-day awareness
        response = self._add_time_awareness(response)
        
        return response
    
    def _add_streak_awareness(self, response: str, emotion: EmotionState) -> str:
        """Add awareness of prolonged emotional state."""
        if emotion == EmotionState.STRESSED and self.emotion_streak >= 3:
            return f"{response}\n\nI notice you've been stressed for a while. Maybe it's time for a real break?"
        
        elif emotion == EmotionState.TIRED and self.emotion_streak >= 3:
            return f"{response}\n\nYou've been tired for some time now. Please consider resting soon."
        
        elif emotion == EmotionState.SAD and self.emotion_streak >= 3:
            return f"{response}\n\nI'm concerned about you. Want to talk or maybe watch something uplifting?"
        
        return response
    
    def _add_time_awareness(self, response: str) -> str:
        """Add time-of-day appropriate suggestions."""
        hour = datetime.now().hour
        
        if hour < 6:
            return f"{response}\n\n(It's very late. You should get some rest!)"
        elif 6 <= hour < 12:
            return f"{response}\n\nGood morning!"
        elif 12 <= hour < 17:
            return f"{response}"
        elif 17 <= hour < 21:
            return f"{response}\n\nGood evening!"
        else:
            return f"{response}\n\n(Getting late - don't forget to wind down soon!)"
    
    def suggest_action(self, emotion: EmotionState) -> Dict:
        """
        Suggest helpful actions based on emotion.
        
        Returns:
            Dictionary with suggested actions
        """
        suggestions = {
            EmotionState.STRESSED: {
                "actions": [
                    "play_calming_music",
                    "dim_lights",
                    "breathing_exercise",
                    "organize_tasks",
                ],
                "message": "Let me help you relax and refocus.",
            },
            
            EmotionState.TIRED: {
                "actions": [
                    "suggest_break",
                    "set_reminder_to_rest",
                    "play_energizing_music",
                    "adjust_screen_brightness",
                ],
                "message": "Your health matters. Let's take care of you.",
            },
            
            EmotionState.SAD: {
                "actions": [
                    "play_uplifting_music",
                    "show_motivational_quotes",
                    "suggest_favorite_activity",
                ],
                "message": "I'm here for you. How about something to lift your spirits?",
            },
            
            EmotionState.FRUSTRATED: {
                "actions": [
                    "help_debug_problem",
                    "break_task_into_steps",
                    "suggest_short_break",
                ],
                "message": "Let's solve this together, step by step.",
            },
            
            EmotionState.EXCITED: {
                "actions": [
                    "channel_energy_to_tasks",
                    "celebrate_achievement",
                ],
                "message": "Love the energy! Let's accomplish something great!",
            },
        }
        
        return suggestions.get(emotion, {
            "actions": [],
            "message": "How can I assist you today?"
        })
    
    def set_personality(self, mode: PersonalityMode):
        """Change JARVIS personality mode."""
        self.personality = mode
        logger.info(f"🎭 Personality set to: {mode.value}")
    
    def get_emotion_report(self) -> Dict:
        """Get report of user's emotional patterns."""
        if not self.emotion_history:
            return {"message": "No emotion data yet"}
        
        # Count emotions
        emotion_counts = {}
        for entry in self.emotion_history:
            emotion = entry["emotion"]
            emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
        
        # Find dominant emotion
        dominant = max(emotion_counts.items(), key=lambda x: x[1])
        
        return {
            "dominant_emotion": dominant[0],
            "emotion_distribution": emotion_counts,
            "total_samples": len(self.emotion_history),
            "current_streak": self.emotion_streak,
            "current_emotion": self.last_emotion.value,
        }
    
    def chat(self, user_input: str, detected_emotion: Optional[EmotionState] = None) -> str:
        """
        Adaptive chat based on emotion and context.
        
        Args:
            user_input: What user said
            detected_emotion: Optional pre-detected emotion
            
        Returns:
            Emotional response
        """
        # Use detected emotion or neutral
        emotion = detected_emotion or EmotionState.NEUTRAL
        
        # Store in context
        self.conversation_context.append(user_input)
        if len(self.conversation_context) > 10:
            self.conversation_context = self.conversation_context[-10:]
        
        # Generate response
        response = self.get_adaptive_response(emotion, user_input)
        
        # Check for specific triggers
        if any(word in user_input.lower() for word in ["tired", "exhausted", "sleepy"]):
            response = "You just told me you're tired! Please rest, I'll still be here. 💤"
        
        elif any(word in user_input.lower() for word in ["sad", "down", "depressed"]):
            response = "I'm sorry you're feeling down. Remember, I'm always here for you. 💙"
        
        elif any(word in user_input.lower() for word in ["happy", "great", "amazing"]):
            response = "That's wonderful to hear! Your happiness makes my circuits happy! 😊"
        
        return response


# Voice personality presets
INDIAN_TEEN_VOICE_SETTINGS = {
    "accent": "indian",
    "age_tone": "young",  # Youthful, energetic
    "warmth": "high",     # Very friendly and warm
    "pitch": "medium-high",  # Feminine, pleasant
    "pace": "moderate",   # Not too fast, easy to understand
    "expressions": [      # Common Indian English expressions
        "yaar",  # friend (casual)
        "arre",  # hey (exclamation)
        "haan",  # yes
        "achha", # okay/I see
    ],
    "cultural_elements": {
        "greetings": ["Namaste", "Hello ji", "Haan, bolo"],
        "encouragement": ["Shabash!", "Bahut achha!", "Well done yaar!"],
        "concern": ["Kya hua?", "Are you okay?", "Sab theek?"],
    }
}


def demo_emotional_voice():
    """Demo the emotional voice system."""
    print("\n" + "="*70)
    print("💖 EMOTIONALLY INTELLIGENT VOICE DEMO")
    print("="*70 + "\n")
    
    voice = EmotionalVoice()
    
    # Test different scenarios
    scenarios = [
        (EmotionState.HAPPY, "Hello JARVIS!"),
        (EmotionState.STRESSED, "I have so much work to do..."),
        (EmotionState.TIRED, "I'm so exhausted"),
        (EmotionState.FRUSTRATED, "This code won't work!"),
        (EmotionState.SAD, "Having a tough day"),
    ]
    
    for emotion, user_input in scenarios:
        print(f"\n👤 User ({emotion.value}): {user_input}")
        response = voice.chat(user_input, emotion)
        print(f"🤖 JARVIS: {response}")
        
        # Show suggestions
        suggestions = voice.suggest_action(emotion)
        if suggestions.get("actions"):
            print(f"   💡 Suggestions: {', '.join(suggestions['actions'])}")
    
    # Show emotion report
    print("\n" + "="*70)
    print("📊 EMOTION REPORT")
    print("="*70)
    report = voice.get_emotion_report()
    print(json.dumps(report, indent=2))
    
    print("\n✅ Emotional Voice Demo Complete!\n")


if __name__ == "__main__":
    demo_emotional_voice()
