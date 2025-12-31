"""
🧠 JARVIS Intent Classification System
Understands user intent and extracts entities from natural language
"""

import os
import re
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
from dataclasses import dataclass, field
import asyncio


class IntentType(str, Enum):
    """Types of user intents"""
    COMMAND = "command"              # Execute an action
    QUERY = "query"                  # Ask a question
    CONVERSATION = "conversation"    # Casual chat
    SYSTEM = "system"                # JARVIS system control
    PLUGIN = "plugin"                # Invoke a plugin
    UNKNOWN = "unknown"              # Could not determine


@dataclass
class Entity:
    """Extracted entity from user input"""
    type: str           # date, time, person, location, number, etc.
    value: Any          # Extracted value
    raw_text: str       # Original text
    confidence: float   # Confidence score (0.0 - 1.0)
    start: int          # Start position in text
    end: int            # End position in text


@dataclass
class Intent:
    """Classified user intent"""
    type: IntentType
    action: Optional[str] = None        # Specific action (e.g., "set_alarm", "search")
    entities: List[Entity] = field(default_factory=list)
    confidence: float = 0.0
    raw_text: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)


class IntentClassifier:
    """
    Classifies user intent using pattern matching and LLM
    
    Features:
    - Rule-based classification for common patterns
    - LLM-based classification for complex queries
    - Entity extraction (dates, times, numbers, etc.)
    - Multi-intent detection
    """
    
    def __init__(self):
        """Initialize intent classifier"""
        self.patterns = self._build_patterns()
        self.llm_manager = None
        
        print("🧠 Intent Classifier initialized")
    
    def _build_patterns(self) -> Dict[IntentType, List[re.Pattern]]:
        """Build regex patterns for intent classification"""
        return {
            IntentType.COMMAND: [
                re.compile(r'\b(set|create|make|start|stop|open|close|play|pause|turn on|turn off)\b', re.I),
                re.compile(r'\b(remind me|schedule|cancel|delete|add|remove)\b', re.I),
                re.compile(r'\b(send|email|message|call|text)\b', re.I),
            ],
            IntentType.QUERY: [
                re.compile(r'\b(what|when|where|who|why|how|which)\b', re.I),
                re.compile(r'\b(tell me|show me|find|search|look up)\b', re.I),
                re.compile(r'\b(is there|are there|do you|can you)\b', re.I),
            ],
            IntentType.SYSTEM: [
                re.compile(r'\b(jarvis|settings|configure|preferences|help)\b', re.I),
                re.compile(r'\b(volume|brightness|mode|status)\b', re.I),
            ],
            IntentType.PLUGIN: [
                re.compile(r'\b(run plugin|execute|invoke|use)\b', re.I),
            ]
        }
    
    async def classify(self, text: str, use_llm: bool = True) -> Intent:
        """
        Classify user intent
        
        Args:
            text: User input text
            use_llm: Use LLM for classification (more accurate)
        
        Returns:
            Classified intent with entities
        """
        text = text.strip()
        
        # First try pattern matching (fast)
        pattern_intent = self._classify_by_patterns(text)
        
        # If confident enough, return pattern result
        if pattern_intent.confidence > 0.8:
            return pattern_intent
        
        # Otherwise, use LLM for better accuracy
        if use_llm:
            llm_intent = await self._classify_by_llm(text)
            
            # Combine results
            if llm_intent.confidence > pattern_intent.confidence:
                return llm_intent
        
        return pattern_intent
    
    def _classify_by_patterns(self, text: str) -> Intent:
        """Classify using regex patterns"""
        scores = {intent_type: 0 for intent_type in IntentType}
        
        for intent_type, patterns in self.patterns.items():
            for pattern in patterns:
                if pattern.search(text):
                    scores[intent_type] += 1
        
        # Get best match
        best_intent = max(scores.items(), key=lambda x: x[1])
        
        if best_intent[1] == 0:
            # No matches, assume conversation
            return Intent(
                type=IntentType.CONVERSATION,
                confidence=0.5,
                raw_text=text
            )
        
        # Calculate confidence
        confidence = min(best_intent[1] / 3.0, 1.0)
        
        return Intent(
            type=best_intent[0],
            confidence=confidence,
            raw_text=text,
            entities=self._extract_entities(text)
        )
    
    async def _classify_by_llm(self, text: str) -> Intent:
        """Classify using LLM (more accurate)"""
        try:
            # Lazy import to avoid circular dependency
            from packages.core.llm_manager import get_llm_manager
            
            manager = get_llm_manager()
            
            prompt = f"""Classify the following user input into one of these intents:
- COMMAND: User wants to execute an action
- QUERY: User is asking a question
- CONVERSATION: User is chatting casually
- SYSTEM: User wants to control JARVIS settings
- PLUGIN: User wants to invoke a plugin

User input: "{text}"

Respond in JSON format:
{{
    "intent": "COMMAND|QUERY|CONVERSATION|SYSTEM|PLUGIN",
    "action": "specific action name (if applicable)",
    "confidence": 0.0-1.0
}}"""

            response = await manager.generate([{"role": "user", "content": prompt}])
            
            # Parse JSON response
            import json
            try:
                result = json.loads(response.content)
                return Intent(
                    type=IntentType(result["intent"].lower()),
                    action=result.get("action"),
                    confidence=result.get("confidence", 0.8),
                    raw_text=text,
                    entities=self._extract_entities(text)
                )
            except (json.JSONDecodeError, KeyError):
                # Fallback to pattern matching
                return self._classify_by_patterns(text)
        
        except Exception as e:
            print(f"⚠️  LLM classification failed: {e}")
            return self._classify_by_patterns(text)
    
    def _extract_entities(self, text: str) -> List[Entity]:
        """Extract entities from text"""
        entities = []
        
        # Extract dates
        date_patterns = [
            (r'\b(today|tomorrow|yesterday)\b', 'date'),
            (r'\b\d{1,2}/\d{1,2}/\d{2,4}\b', 'date'),
            (r'\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b', 'date'),
        ]
        
        # Extract times
        time_patterns = [
            (r'\b\d{1,2}:\d{2}\s*(am|pm)?\b', 'time'),
            (r'\b(morning|afternoon|evening|night)\b', 'time'),
        ]
        
        # Extract numbers
        number_pattern = r'\b\d+\b'
        
        # Apply patterns
        for pattern, entity_type in date_patterns + time_patterns:
            for match in re.finditer(pattern, text, re.I):
                entities.append(Entity(
                    type=entity_type,
                    value=match.group(),
                    raw_text=match.group(),
                    confidence=0.9,
                    start=match.start(),
                    end=match.end()
                ))
        
        return entities


class EntityExtractor:
    """
    Extract and normalize entities from text
    Uses spaCy for advanced entity recognition
    """
    
    def __init__(self):
        """Initialize entity extractor"""
        self.nlp = None
        print("📊 Entity Extractor initialized")
    
    def load_model(self):
        """Load spaCy model"""
        try:
            import spacy
            self.nlp = spacy.load("en_core_web_sm")
            print("✅ spaCy model loaded")
        except ImportError:
            print("⚠️  spaCy not installed. Run: pip install spacy")
            print("⚠️  Then: python -m spacy download en_core_web_sm")
        except OSError:
            print("⚠️  spaCy model not found. Run: python -m spacy download en_core_web_sm")
    
    def extract(self, text: str) -> List[Entity]:
        """Extract entities using spaCy"""
        if not self.nlp:
            self.load_model()
        
        if not self.nlp:
            return []
        
        doc = self.nlp(text)
        entities = []
        
        for ent in doc.ents:
            entities.append(Entity(
                type=ent.label_.lower(),
                value=ent.text,
                raw_text=ent.text,
                confidence=0.9,
                start=ent.start_char,
                end=ent.end_char
            ))
        
        return entities


# Predefined intents for common actions
COMMON_INTENTS = {
    "set_alarm": {
        "patterns": ["set alarm", "wake me up", "alarm for"],
        "required_entities": ["time"]
    },
    "weather": {
        "patterns": ["weather", "temperature", "forecast"],
        "required_entities": []
    },
    "reminder": {
        "patterns": ["remind me", "reminder", "don't forget"],
        "required_entities": ["time", "date"]
    },
    "search": {
        "patterns": ["search", "look up", "find"],
        "required_entities": []
    },
    "play_music": {
        "patterns": ["play", "music", "song"],
        "required_entities": []
    }
}


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      🧠 JARVIS INTENT CLASSIFIER TESTER 🧠      ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_classifier():
        classifier = IntentClassifier()
        
        # Test cases
        test_inputs = [
            "Set an alarm for 7:30 AM tomorrow",
            "What's the weather like today?",
            "Remind me to call John at 3 PM",
            "How are you doing?",
            "Search for Python tutorials",
            "Turn on the lights",
            "Tell me about quantum computing"
        ]
        
        print("\n🧪 Testing Intent Classification:\n")
        
        for text in test_inputs:
            intent = await classifier.classify(text, use_llm=False)
            
            print(f"Input: '{text}'")
            print(f"  Intent: {intent.type.value}")
            print(f"  Confidence: {intent.confidence:.2f}")
            if intent.entities:
                print(f"  Entities: {[f'{e.type}={e.value}' for e in intent.entities]}")
            print()
        
        print("✅ Intent classification test complete!")
    
    asyncio.run(test_classifier())
