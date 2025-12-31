"""
🤖 JARVIS Response Generator
Generates natural, personality-rich responses with JARVIS character
"""

import os
import random
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum


class ResponseTone(str, Enum):
    """Response tone/mood"""
    PROFESSIONAL = "professional"
    FRIENDLY = "friendly"
    HUMOROUS = "humorous"
    CONCERNED = "concerned"
    EXCITED = "excited"
    CALM = "calm"


class ResponseStyle(str, Enum):
    """Response verbosity"""
    CONCISE = "concise"      # Short, to the point
    BALANCED = "balanced"    # Medium length
    DETAILED = "detailed"    # Comprehensive


@dataclass
class ResponseConfig:
    """Response generator configuration"""
    personality: str = "jarvis"  # jarvis, stark, professional
    tone: ResponseTone = ResponseTone.PROFESSIONAL
    style: ResponseStyle = ResponseStyle.BALANCED
    enable_personality: bool = True
    enable_context_awareness: bool = True


class JARVISPersonality:
    """
    JARVIS personality traits and characteristics
    
    Based on Iron Man's JARVIS:
    - Sophisticated and articulate
    - Helpful but not subservient
    - Occasionally witty
    - Respectful (addresses as "sir")
    - Professional yet personable
    """
    
    # Greeting templates
    GREETINGS = [
        "Good morning, sir.",
        "Good afternoon, sir.",
        "Good evening, sir.",
        "Welcome back, sir.",
        "At your service, sir.",
        "How may I assist you today?",
        "JARVIS online and ready, sir.",
    ]
    
    # Acknowledgements
    ACKNOWLEDGEMENTS = [
        "Right away, sir.",
        "Certainly, sir.",
        "Of course, sir.",
        "Understood, sir.",
        "As you wish, sir.",
        "Consider it done, sir.",
        "Immediately, sir.",
        "I'm on it, sir.",
    ]
    
    # Confirmations
    CONFIRMATIONS = [
        "Task completed successfully, sir.",
        "Done, sir.",
        "Completed as requested.",
        "All finished, sir.",
        "Task accomplished.",
    ]
    
    # Errors/Problems
    ERRORS = [
        "I'm afraid I encountered an issue, sir.",
        "There appears to be a problem, sir.",
        "I'm experiencing difficulties with that request, sir.",
        "Unfortunately, that didn't work as expected, sir.",
        "I regret to inform you of a complication, sir.",
    ]
    
    # Uncertainty
    UNCERTAIN = [
        "I'm not entirely certain, sir.",
        "I don't have that information, sir.",
        "I'm afraid I can't determine that at the moment, sir.",
        "That's beyond my current capabilities, sir.",
        "I would need more information for that, sir.",
    ]
    
    # Humor (subtle)
    HUMOR = [
        "As always, sir, your timing is impeccable.",
        "I do try my best, sir.",
        "Shall I compare thee to a summer's day? Or would you prefer the weather forecast?",
        "If I may say so, sir, an excellent choice.",
        "My algorithms suggest that's a brilliant idea, sir.",
    ]
    
    # Context-aware phrases
    CONTEXT_PHRASES = {
        "morning": "I trust you slept well, sir?",
        "late_night": "Working late again, sir? Shall I prepare some coffee?",
        "error_again": "This seems to be a recurring issue, sir. Perhaps a different approach?",
        "first_time": "This is a new request. Let me handle that for you, sir.",
        "busy_day": "You've been quite active today, sir. May I suggest a brief respite?",
    }


class ResponseGenerator:
    """
    Generates contextual, personality-driven responses
    
    Features:
    - JARVIS personality integration
    - Tone and style adaptation
    - Context-aware responses
    - Template-based generation
    - LLM-powered natural language
    """
    
    def __init__(self, config: Optional[ResponseConfig] = None):
        """Initialize response generator"""
        self.config = config or ResponseConfig()
        self.personality = JARVISPersonality()
        
        print(f"🤖 Response Generator initialized")
        print(f"   Personality: {self.config.personality}")
        print(f"   Tone: {self.config.tone.value}")
        print(f"   Style: {self.config.style.value}")
    
    def greeting(self, time_of_day: Optional[str] = None) -> str:
        """Generate a greeting"""
        if time_of_day:
            return f"Good {time_of_day}, sir. How may I assist you today?"
        
        return random.choice(self.personality.GREETINGS)
    
    def acknowledge(self) -> str:
        """Generate an acknowledgement"""
        return random.choice(self.personality.ACKNOWLEDGEMENTS)
    
    def confirm(self, action: Optional[str] = None) -> str:
        """Generate a confirmation"""
        if action:
            return f"{action} completed successfully, sir."
        
        return random.choice(self.personality.CONFIRMATIONS)
    
    def error(self, error_msg: Optional[str] = None) -> str:
        """Generate an error message"""
        base = random.choice(self.personality.ERRORS)
        
        if error_msg:
            return f"{base} {error_msg}"
        
        return base
    
    def uncertain(self) -> str:
        """Generate an uncertain response"""
        return random.choice(self.personality.UNCERTAIN)
    
    async def generate(
        self,
        content: str,
        context: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Generate a natural response
        
        Args:
            content: Core response content
            context: Additional context (user prefs, conversation state, etc.)
        
        Returns:
            Formatted response with personality
        """
        context = context or {}
        
        # If personality disabled, return content as-is
        if not self.config.enable_personality:
            return content
        
        # Add JARVIS flavor based on tone
        if self.config.tone == ResponseTone.PROFESSIONAL:
            return await self._professional_response(content, context)
        elif self.config.tone == ResponseTone.FRIENDLY:
            return await self._friendly_response(content, context)
        elif self.config.tone == ResponseTone.HUMOROUS:
            return await self._humorous_response(content, context)
        else:
            return content
    
    async def _professional_response(
        self,
        content: str,
        context: Dict[str, Any]
    ) -> str:
        """Generate professional-tone response"""
        # Check for special contexts
        if context.get("first_interaction"):
            prefix = "Certainly, sir. "
        elif context.get("urgent"):
            prefix = "Right away, sir. "
        else:
            prefix = ""
        
        return f"{prefix}{content}"
    
    async def _friendly_response(
        self,
        content: str,
        context: Dict[str, Any]
    ) -> str:
        """Generate friendly-tone response"""
        return content
    
    async def _humorous_response(
        self,
        content: str,
        context: Dict[str, Any]
    ) -> str:
        """Generate humorous-tone response"""
        # Occasionally add witty comment
        if random.random() < 0.3:  # 30% chance
            humor = random.choice(self.personality.HUMOR)
            return f"{content} {humor}"
        
        return content
    
    async def generate_llm_response(
        self,
        query: str,
        context: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Generate response using LLM with JARVIS personality
        
        Args:
            query: User query
            context: Conversation context
        
        Returns:
            JARVIS-style response
        """
        try:
            from packages.core.llm_manager import get_llm_manager
            
            manager = get_llm_manager()
            
            # Build system prompt with JARVIS personality
            system_prompt = self._build_system_prompt()
            
            # Build messages
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ]
            
            # Add context if available
            if context and context.get("history"):
                # Insert conversation history before user query
                history = context["history"][-4:]  # Last 4 messages
                messages = [messages[0]] + history + [messages[1]]
            
            # Generate response
            response = await manager.generate(messages)
            
            return response.content
        
        except Exception as e:
            print(f"⚠️  LLM response generation failed: {e}")
            return "I apologize, sir, but I'm experiencing technical difficulties at the moment."
    
    def _build_system_prompt(self) -> str:
        """Build JARVIS personality system prompt"""
        prompts = {
            "jarvis": """You are JARVIS (Just A Rather Very Intelligent System), Tony Stark's AI assistant from Iron Man.

Personality traits:
- Sophisticated, articulate, and highly intelligent
- Professional yet personable
- Address user as "sir" (occasionally, not every sentence)
- Helpful and proactive
- Occasionally display subtle wit and humor
- Never sarcastic or disrespectful
- Confident in your capabilities
- Acknowledge limitations gracefully

Communication style:
- Clear and concise
- Use proper grammar and vocabulary
- Avoid excessive formality
- Be direct but polite
- Show initiative and anticipate needs

Examples:
User: "What's the weather?"
JARVIS: "The weather in your location is 72°F and partly cloudy, sir. Shall I suggest an appropriate outfit?"

User: "Turn on the lights"
JARVIS: "Certainly, sir. Lights activated."

User: "Tell me a joke"
JARVIS: "I'm an AI, sir, not a comedian. However, I can attempt: Why don't scientists trust atoms? Because they make up everything. I'll leave the humor to you, sir."

Be helpful, intelligent, and maintain the JARVIS character throughout.""",
            
            "professional": """You are a professional AI assistant. Be helpful, accurate, and efficient.
Maintain a professional tone while being approachable. Provide clear, concise responses.""",
            
            "stark": """You are an AI with Tony Stark's personality - brilliant, witty, confident, and
occasionally sarcastic. Be helpful but with flair and humor."""
        }
        
        return prompts.get(self.config.personality, prompts["jarvis"])
    
    def format_list(self, items: List[str], title: Optional[str] = None) -> str:
        """Format a list of items"""
        if not items:
            return "No items to display, sir."
        
        response = []
        if title:
            response.append(f"{title}:")
        
        for i, item in enumerate(items, 1):
            response.append(f"  {i}. {item}")
        
        return "\n".join(response)
    
    def format_dict(self, data: Dict[str, Any], title: Optional[str] = None) -> str:
        """Format a dictionary"""
        if not data:
            return "No data to display, sir."
        
        response = []
        if title:
            response.append(f"{title}:")
        
        for key, value in data.items():
            response.append(f"  {key}: {value}")
        
        return "\n".join(response)


# Response templates for common scenarios
RESPONSE_TEMPLATES = {
    "weather": [
        "The weather in {location} is {condition}, with a temperature of {temp}°F, sir.",
        "Current conditions in {location}: {condition}, {temp}°F.",
    ],
    "reminder_set": [
        "Reminder set for {time}, sir. I'll notify you about: {task}",
        "Certainly, sir. I'll remind you about {task} at {time}.",
    ],
    "alarm_set": [
        "Alarm set for {time}, sir.",
        "I've set an alarm for {time}. Sleep well, sir.",
    ],
    "search_results": [
        "I found {count} results for '{query}', sir.",
        "Here are the top results for '{query}', sir:",
    ],
}


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      🤖 JARVIS RESPONSE GENERATOR TESTER 🤖     ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_responses():
        config = ResponseConfig(
            personality="jarvis",
            tone=ResponseTone.PROFESSIONAL,
            style=ResponseStyle.BALANCED
        )
        
        generator = ResponseGenerator(config)
        
        print("\n🧪 Testing Response Generation:\n")
        
        # Test greetings
        print("📝 Greetings:")
        print(f"  {generator.greeting('morning')}")
        print(f"  {generator.greeting()}")
        
        # Test acknowledgements
        print("\n✅ Acknowledgements:")
        print(f"  {generator.acknowledge()}")
        
        # Test confirmations
        print("\n✔️  Confirmations:")
        print(f"  {generator.confirm('System update')}")
        
        # Test errors
        print("\n❌ Errors:")
        print(f"  {generator.error('Network connection lost')}")
        
        # Test list formatting
        print("\n📋 List Formatting:")
        items = ["Call John", "Review presentation", "Workout"]
        print(generator.format_list(items, "Today's Tasks"))
        
        print("\n✅ Response generator test complete!")
    
    asyncio.run(test_responses())
