"""
🧠 JARVIS Context Manager
Maintains conversation context, memory, and user preferences
"""

import os
import json
import asyncio
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from dataclasses import dataclass, field, asdict
from pathlib import Path
from collections import deque


@dataclass
class Message:
    """Conversation message"""
    role: str  # user, assistant, system
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ConversationSession:
    """Conversation session"""
    session_id: str
    user_id: str
    messages: List[Message] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    context: Dict[str, Any] = field(default_factory=dict)


@dataclass
class UserPreferences:
    """User preferences and settings"""
    user_id: str
    voice_profile: str = "professional"
    language: str = "en"
    timezone: str = "UTC"
    response_style: str = "balanced"  # concise, balanced, detailed
    enable_memory: bool = True
    enable_personalization: bool = True
    preferences: Dict[str, Any] = field(default_factory=dict)


class ContextManager:
    """
    Manages conversation context and memory
    
    Features:
    - Short-term memory (current session)
    - Long-term memory (persistent across sessions)
    - User preferences
    - Context summarization
    - Memory search and retrieval
    """
    
    def __init__(
        self,
        max_history: int = 50,
        context_window: int = 10,
        storage_path: Optional[str] = None
    ):
        """
        Initialize context manager
        
        Args:
            max_history: Maximum messages to keep in memory
            context_window: Number of recent messages to include in context
            storage_path: Path to store persistent data
        """
        self.max_history = max_history
        self.context_window = context_window
        
        # Storage
        self.storage_path = Path(storage_path or "data/context")
        self.storage_path.mkdir(parents=True, exist_ok=True)
        
        # In-memory storage
        self.sessions: Dict[str, ConversationSession] = {}
        self.preferences: Dict[str, UserPreferences] = {}
        self.memory: Dict[str, List[Dict]] = {}  # Long-term memory by user
        
        print(f"🧠 Context Manager initialized")
        print(f"   Max history: {max_history} messages")
        print(f"   Context window: {context_window} messages")
        print(f"   Storage: {self.storage_path}")
    
    def create_session(self, user_id: str, session_id: Optional[str] = None) -> str:
        """Create a new conversation session"""
        if not session_id:
            from uuid import uuid4
            session_id = str(uuid4())
        
        session = ConversationSession(
            session_id=session_id,
            user_id=user_id
        )
        
        self.sessions[session_id] = session
        
        print(f"📝 Created session: {session_id[:8]}... for user {user_id}")
        return session_id
    
    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
        metadata: Optional[Dict] = None
    ):
        """Add a message to the conversation"""
        if session_id not in self.sessions:
            raise ValueError(f"Session not found: {session_id}")
        
        session = self.sessions[session_id]
        
        message = Message(
            role=role,
            content=content,
            metadata=metadata or {}
        )
        
        session.messages.append(message)
        session.updated_at = datetime.now()
        
        # Trim history if too long
        if len(session.messages) > self.max_history:
            # Keep first message (usually system prompt) and recent messages
            session.messages = (
                [session.messages[0]] + 
                session.messages[-(self.max_history - 1):]
            )
    
    def get_context(
        self,
        session_id: str,
        window: Optional[int] = None
    ) -> List[Dict[str, str]]:
        """
        Get recent conversation context
        
        Args:
            session_id: Session ID
            window: Number of recent messages (default: context_window)
        
        Returns:
            List of messages in format [{"role": "...", "content": "..."}]
        """
        if session_id not in self.sessions:
            return []
        
        session = self.sessions[session_id]
        window = window or self.context_window
        
        # Get recent messages
        recent_messages = session.messages[-window:]
        
        return [
            {"role": msg.role, "content": msg.content}
            for msg in recent_messages
        ]
    
    def get_full_history(self, session_id: str) -> List[Message]:
        """Get full conversation history"""
        if session_id not in self.sessions:
            return []
        
        return self.sessions[session_id].messages
    
    def update_context(self, session_id: str, key: str, value: Any):
        """Update session context metadata"""
        if session_id not in self.sessions:
            raise ValueError(f"Session not found: {session_id}")
        
        self.sessions[session_id].context[key] = value
        self.sessions[session_id].updated_at = datetime.now()
    
    def get_context_value(self, session_id: str, key: str, default: Any = None) -> Any:
        """Get value from session context"""
        if session_id not in self.sessions:
            return default
        
        return self.sessions[session_id].context.get(key, default)
    
    async def summarize_context(self, session_id: str) -> str:
        """Generate a summary of the conversation so far"""
        if session_id not in self.sessions:
            return ""
        
        session = self.sessions[session_id]
        
        if len(session.messages) < 5:
            return ""  # Not enough for summary
        
        # Use LLM to generate summary
        try:
            from packages.core.llm_manager import get_llm_manager
            
            manager = get_llm_manager()
            
            # Get messages for summary
            messages_text = "\n".join([
                f"{msg.role}: {msg.content}"
                for msg in session.messages[-20:]  # Last 20 messages
            ])
            
            prompt = f"""Summarize this conversation concisely (2-3 sentences):

{messages_text}

Summary:"""
            
            response = await manager.generate([
                {"role": "user", "content": prompt}
            ])
            
            summary = response.content.strip()
            
            # Store summary in context
            self.update_context(session_id, "summary", summary)
            
            return summary
        
        except Exception as e:
            print(f"⚠️  Failed to generate summary: {e}")
            return ""
    
    def set_preferences(self, user_id: str, preferences: UserPreferences):
        """Set user preferences"""
        self.preferences[user_id] = preferences
        self._save_preferences(user_id)
    
    def get_preferences(self, user_id: str) -> UserPreferences:
        """Get user preferences"""
        if user_id not in self.preferences:
            # Load from disk or create default
            self._load_preferences(user_id)
        
        return self.preferences.get(user_id, UserPreferences(user_id=user_id))
    
    def remember(self, user_id: str, key: str, value: Any):
        """Store something in long-term memory"""
        if user_id not in self.memory:
            self.memory[user_id] = []
        
        memory_item = {
            "key": key,
            "value": value,
            "timestamp": datetime.now().isoformat()
        }
        
        self.memory[user_id].append(memory_item)
        self._save_memory(user_id)
        
        print(f"💾 Remembered: {key} = {value}")
    
    def recall(self, user_id: str, key: str) -> Optional[Any]:
        """Retrieve from long-term memory"""
        if user_id not in self.memory:
            self._load_memory(user_id)
        
        if user_id not in self.memory:
            return None
        
        # Find most recent matching key
        for item in reversed(self.memory[user_id]):
            if item["key"] == key:
                return item["value"]
        
        return None
    
    def search_memory(self, user_id: str, query: str) -> List[Dict]:
        """Search long-term memory"""
        if user_id not in self.memory:
            self._load_memory(user_id)
        
        if user_id not in self.memory:
            return []
        
        # Simple text search
        query_lower = query.lower()
        results = []
        
        for item in self.memory[user_id]:
            if (query_lower in item["key"].lower() or
                query_lower in str(item["value"]).lower()):
                results.append(item)
        
        return results
    
    def _save_session(self, session_id: str):
        """Save session to disk"""
        if session_id not in self.sessions:
            return
        
        session = self.sessions[session_id]
        path = self.storage_path / f"session_{session_id}.json"
        
        with open(path, 'w') as f:
            json.dump(asdict(session), f, default=str, indent=2)
    
    def _load_session(self, session_id: str) -> Optional[ConversationSession]:
        """Load session from disk"""
        path = self.storage_path / f"session_{session_id}.json"
        
        if not path.exists():
            return None
        
        try:
            with open(path, 'r') as f:
                data = json.load(f)
                # TODO: Properly deserialize datetime fields
                return ConversationSession(**data)
        except Exception as e:
            print(f"⚠️  Failed to load session: {e}")
            return None
    
    def _save_preferences(self, user_id: str):
        """Save preferences to disk"""
        if user_id not in self.preferences:
            return
        
        path = self.storage_path / f"preferences_{user_id}.json"
        
        with open(path, 'w') as f:
            json.dump(asdict(self.preferences[user_id]), f, indent=2)
    
    def _load_preferences(self, user_id: str):
        """Load preferences from disk"""
        path = self.storage_path / f"preferences_{user_id}.json"
        
        if not path.exists():
            return
        
        try:
            with open(path, 'r') as f:
                data = json.load(f)
                self.preferences[user_id] = UserPreferences(**data)
        except Exception as e:
            print(f"⚠️  Failed to load preferences: {e}")
    
    def _save_memory(self, user_id: str):
        """Save memory to disk"""
        if user_id not in self.memory:
            return
        
        path = self.storage_path / f"memory_{user_id}.json"
        
        with open(path, 'w') as f:
            json.dump(self.memory[user_id], f, indent=2)
    
    def _load_memory(self, user_id: str):
        """Load memory from disk"""
        path = self.storage_path / f"memory_{user_id}.json"
        
        if not path.exists():
            return
        
        try:
            with open(path, 'r') as f:
                self.memory[user_id] = json.load(f)
        except Exception as e:
            print(f"⚠️  Failed to load memory: {e}")
    
    def cleanup_old_sessions(self, days: int = 30):
        """Remove sessions older than specified days"""
        cutoff = datetime.now() - timedelta(days=days)
        
        to_remove = []
        for session_id, session in self.sessions.items():
            if session.updated_at < cutoff:
                to_remove.append(session_id)
        
        for session_id in to_remove:
            del self.sessions[session_id]
            print(f"🧹 Cleaned up old session: {session_id[:8]}...")


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║       🧠 JARVIS CONTEXT MANAGER TESTER 🧠       ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_context():
        manager = ContextManager()
        
        # Create session
        user_id = "test_user"
        session_id = manager.create_session(user_id)
        
        print(f"\n✅ Created session: {session_id[:8]}...\n")
        
        # Simulate conversation
        manager.add_message(session_id, "system", "You are JARVIS, a helpful AI assistant.")
        manager.add_message(session_id, "user", "Hello JARVIS!")
        manager.add_message(session_id, "assistant", "Good morning, sir. How may I assist you today?")
        manager.add_message(session_id, "user", "What's my name?")
        
        # Store user name in memory
        manager.remember(user_id, "name", "Tony Stark")
        
        # Get context
        context = manager.get_context(session_id)
        
        print("📝 Conversation Context:")
        for msg in context:
            print(f"   {msg['role']}: {msg['content']}")
        
        # Recall memory
        name = manager.recall(user_id, "name")
        print(f"\n💾 Recalled from memory: name = {name}")
        
        # Set preferences
        prefs = UserPreferences(
            user_id=user_id,
            voice_profile="professional",
            response_style="detailed"
        )
        manager.set_preferences(user_id, prefs)
        
        print(f"\n⚙️  User preferences set: {prefs.voice_profile}, {prefs.response_style}")
        
        print("\n✅ Context manager test complete!")
    
    asyncio.run(test_context())
