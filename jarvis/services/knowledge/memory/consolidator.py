"""
🧠 JARVIS Memory Consolidation System
Convert short-term conversations into long-term knowledge
"""

import asyncio
from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum


class MemoryType(Enum):
    """Types of memories"""
    EPISODIC = "episodic"  # Specific events/conversations
    SEMANTIC = "semantic"  # Facts and knowledge
    PROCEDURAL = "procedural"  # How to do things
    WORKING = "working"  # Temporary, current context


class MemoryPriority(Enum):
    """Memory importance levels"""
    CRITICAL = 5  # Never forget
    HIGH = 4  # Important
    MEDIUM = 3  # Regular
    LOW = 2  # Minor
    MINIMAL = 1  # Can be compressed heavily


@dataclass
class ConversationTurn:
    """Single conversation exchange"""
    user_message: str
    assistant_message: str
    timestamp: datetime
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class Memory:
    """A consolidated memory"""
    id: str
    content: str
    memory_type: MemoryType
    priority: MemoryPriority
    created_at: datetime
    last_accessed: datetime
    access_count: int = 0
    tags: List[str] = None
    related_memories: List[str] = None
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.related_memories is None:
            self.related_memories = []
        if self.metadata is None:
            self.metadata = {}


class ConversationSummarizer:
    """
    Summarize conversations into concise memories
    
    Uses LLM to create hierarchical summaries
    """
    
    def __init__(self, llm_manager=None):
        """
        Initialize conversation summarizer
        
        Args:
            llm_manager: LLM for generating summaries
        """
        self.llm_manager = llm_manager
        
        print("📝 Conversation Summarizer initialized")
    
    async def summarize_conversation(
        self,
        turns: List[ConversationTurn],
        max_length: int = 200
    ) -> str:
        """
        Summarize a conversation into key points
        
        Args:
            turns: List of conversation turns
            max_length: Maximum summary length
        
        Returns:
            Conversation summary
        """
        if not turns:
            return ""
        
        print(f"📝 Summarizing {len(turns)} conversation turns...")
        
        # Build conversation text
        conversation = []
        for turn in turns:
            conversation.append(f"User: {turn.user_message}")
            conversation.append(f"Assistant: {turn.assistant_message}")
        
        conversation_text = "\n".join(conversation)
        
        # Generate summary with LLM
        if self.llm_manager:
            summary = await self._llm_summarize(conversation_text, max_length)
        else:
            # Fallback: Extract key sentences
            summary = self._extractive_summarize(conversation_text, max_length)
        
        print(f"✅ Generated summary ({len(summary)} chars)")
        return summary
    
    async def _llm_summarize(self, text: str, max_length: int) -> str:
        """Use LLM to generate summary"""
        from packages.core.llm_manager import Message
        
        prompt = f"""Summarize this conversation into key points. Keep it concise and factual.
Maximum length: {max_length} characters.

Conversation:
{text}

Summary (key points only):"""

        messages = [Message(role="user", content=prompt)]
        
        response = await self.llm_manager.generate(messages, max_tokens=max_length)
        return response.content.strip()
    
    def _extractive_summarize(self, text: str, max_length: int) -> str:
        """Simple extractive summarization"""
        sentences = text.split('. ')
        
        # Take first few sentences up to max_length
        summary = []
        current_length = 0
        
        for sentence in sentences:
            if current_length + len(sentence) > max_length:
                break
            summary.append(sentence)
            current_length += len(sentence)
        
        return '. '.join(summary) + '.'
    
    async def hierarchical_summarize(
        self,
        turns: List[ConversationTurn],
        levels: int = 3
    ) -> Dict[str, str]:
        """
        Create multi-level summaries
        
        Args:
            turns: Conversation turns
            levels: Number of summary levels
        
        Returns:
            Dict of summaries at different levels
        """
        summaries = {}
        
        # Level 1: Detailed (50% compression)
        summaries['detailed'] = await self.summarize_conversation(turns, max_length=500)
        
        # Level 2: Standard (80% compression)
        summaries['standard'] = await self.summarize_conversation(turns, max_length=200)
        
        # Level 3: Brief (95% compression)
        summaries['brief'] = await self.summarize_conversation(turns, max_length=50)
        
        return summaries


class FactExtractor:
    """
    Extract factual knowledge from conversations
    
    Identifies facts, entities, relationships for knowledge graph
    """
    
    def __init__(self, llm_manager=None):
        """
        Initialize fact extractor
        
        Args:
            llm_manager: LLM for fact extraction
        """
        self.llm_manager = llm_manager
        
        print("🔍 Fact Extractor initialized")
    
    async def extract_facts(
        self,
        conversation_text: str
    ) -> List[Dict[str, any]]:
        """
        Extract facts from conversation
        
        Args:
            conversation_text: Conversation to analyze
        
        Returns:
            List of extracted facts
        """
        print("🔍 Extracting facts from conversation...")
        
        if self.llm_manager:
            facts = await self._llm_extract_facts(conversation_text)
        else:
            # Fallback: Pattern-based extraction
            facts = self._pattern_extract_facts(conversation_text)
        
        print(f"✅ Extracted {len(facts)} facts")
        return facts
    
    async def _llm_extract_facts(self, text: str) -> List[Dict[str, any]]:
        """Use LLM to extract facts"""
        from packages.core.llm_manager import Message
        
        prompt = f"""Extract factual statements from this conversation. 
Format each fact as: Subject | Predicate | Object

Example:
- Tony Stark | created | JARVIS
- Arc Reactor | powers | Iron Man suit
- Stark Industries | located in | California

Conversation:
{text}

Facts (one per line):"""

        messages = [Message(role="user", content=prompt)]
        
        response = await self.llm_manager.generate(messages)
        
        # Parse facts
        facts = []
        for line in response.content.strip().split('\n'):
            line = line.strip('- ').strip()
            if '|' in line:
                parts = [p.strip() for p in line.split('|')]
                if len(parts) == 3:
                    facts.append({
                        'subject': parts[0],
                        'predicate': parts[1],
                        'object': parts[2],
                        'source': 'conversation',
                        'confidence': 0.8
                    })
        
        return facts
    
    def _pattern_extract_facts(self, text: str) -> List[Dict[str, any]]:
        """Simple pattern-based fact extraction"""
        import re
        
        facts = []
        
        # Pattern: X is a Y
        pattern1 = r'(\w+(?:\s+\w+)*)\s+is\s+(?:a|an)\s+(\w+(?:\s+\w+)*)'
        for match in re.finditer(pattern1, text, re.IGNORECASE):
            facts.append({
                'subject': match.group(1),
                'predicate': 'is_a',
                'object': match.group(2),
                'source': 'pattern',
                'confidence': 0.6
            })
        
        # Pattern: X created Y
        pattern2 = r'(\w+(?:\s+\w+)*)\s+created\s+(\w+(?:\s+\w+)*)'
        for match in re.finditer(pattern2, text, re.IGNORECASE):
            facts.append({
                'subject': match.group(1),
                'predicate': 'created',
                'object': match.group(2),
                'source': 'pattern',
                'confidence': 0.7
            })
        
        return facts


class MemoryConsolidator:
    """
    Main memory consolidation system
    
    Converts working memory (conversations) into long-term memory:
    1. Summarize conversations
    2. Extract facts
    3. Identify important memories
    4. Store in knowledge graph and vector DB
    5. Periodic cleanup and compression
    """
    
    def __init__(
        self,
        llm_manager=None,
        knowledge_graph=None,
        vector_store=None
    ):
        """
        Initialize memory consolidator
        
        Args:
            llm_manager: LLM for processing
            knowledge_graph: Knowledge graph for facts
            vector_store: Vector DB for semantic search
        """
        self.llm_manager = llm_manager
        self.knowledge_graph = knowledge_graph
        self.vector_store = vector_store
        
        self.summarizer = ConversationSummarizer(llm_manager)
        self.fact_extractor = FactExtractor(llm_manager)
        
        self.working_memory: List[ConversationTurn] = []
        self.long_term_memory: List[Memory] = []
        
        print("🧠 Memory Consolidator initialized")
    
    def add_conversation_turn(
        self,
        user_message: str,
        assistant_message: str,
        metadata: Optional[Dict] = None
    ):
        """
        Add a conversation turn to working memory
        
        Args:
            user_message: User's message
            assistant_message: Assistant's response
            metadata: Optional metadata
        """
        turn = ConversationTurn(
            user_message=user_message,
            assistant_message=assistant_message,
            timestamp=datetime.now(),
            metadata=metadata or {}
        )
        
        self.working_memory.append(turn)
        
        print(f"💭 Added to working memory ({len(self.working_memory)} turns)")
    
    async def consolidate(
        self,
        min_turns: int = 10,
        force: bool = False
    ) -> Dict[str, any]:
        """
        Consolidate working memory into long-term memory
        
        Args:
            min_turns: Minimum turns before consolidation
            force: Force consolidation even if below min_turns
        
        Returns:
            Consolidation statistics
        """
        if len(self.working_memory) < min_turns and not force:
            print(f"⏳ Not enough turns for consolidation ({len(self.working_memory)}/{min_turns})")
            return {'consolidated': False, 'reason': 'insufficient_turns'}
        
        print(f"\n🧠 Consolidating {len(self.working_memory)} conversation turns...")
        
        stats = {
            'consolidated': True,
            'turns_processed': len(self.working_memory),
            'summaries_created': 0,
            'facts_extracted': 0,
            'memories_created': 0
        }
        
        # Step 1: Generate summary
        print("📝 Step 1: Generating summary...")
        summaries = await self.summarizer.hierarchical_summarize(self.working_memory)
        stats['summaries_created'] = len(summaries)
        
        # Step 2: Extract facts
        print("🔍 Step 2: Extracting facts...")
        conversation_text = "\n".join([
            f"User: {turn.user_message}\nAssistant: {turn.assistant_message}"
            for turn in self.working_memory
        ])
        facts = await self.fact_extractor.extract_facts(conversation_text)
        stats['facts_extracted'] = len(facts)
        
        # Step 3: Create episodic memory
        print("💾 Step 3: Creating episodic memory...")
        episodic_memory = Memory(
            id=f"episodic_{datetime.now().timestamp()}",
            content=summaries['standard'],
            memory_type=MemoryType.EPISODIC,
            priority=self._calculate_priority(self.working_memory),
            created_at=self.working_memory[0].timestamp,
            last_accessed=datetime.now(),
            tags=self._extract_tags(summaries['standard']),
            metadata={
                'turn_count': len(self.working_memory),
                'summaries': summaries,
                'fact_count': len(facts)
            }
        )
        self.long_term_memory.append(episodic_memory)
        stats['memories_created'] += 1
        
        # Step 4: Store facts in knowledge graph
        if self.knowledge_graph and facts:
            print("🕸️  Step 4: Storing facts in knowledge graph...")
            for fact in facts:
                try:
                    # Add entities and relationships
                    self.knowledge_graph.add_entity(
                        entity_id=fact['subject'].lower().replace(' ', '_'),
                        name=fact['subject'],
                        entity_type='CONCEPT'
                    )
                    self.knowledge_graph.add_entity(
                        entity_id=fact['object'].lower().replace(' ', '_'),
                        name=fact['object'],
                        entity_type='CONCEPT'
                    )
                    self.knowledge_graph.add_relationship(
                        from_entity=fact['subject'].lower().replace(' ', '_'),
                        to_entity=fact['object'].lower().replace(' ', '_'),
                        relationship_type=fact['predicate'].upper(),
                        properties={'source': 'conversation', 'confidence': fact['confidence']}
                    )
                except Exception as e:
                    print(f"⚠️  Failed to store fact: {e}")
        
        # Step 5: Index in vector store for semantic search
        if self.vector_store:
            print("🔍 Step 5: Indexing in vector store...")
            # Index the summary for semantic search
            # (Implementation depends on vector store interface)
        
        # Step 6: Clear working memory
        print("🗑️  Step 6: Clearing working memory...")
        self.working_memory.clear()
        
        print(f"\n✅ Consolidation complete!")
        print(f"   Summaries: {stats['summaries_created']}")
        print(f"   Facts: {stats['facts_extracted']}")
        print(f"   Memories: {stats['memories_created']}")
        
        return stats
    
    def _calculate_priority(self, turns: List[ConversationTurn]) -> MemoryPriority:
        """Calculate memory priority based on conversation characteristics"""
        # Simple heuristic: longer conversations = higher priority
        if len(turns) > 50:
            return MemoryPriority.HIGH
        elif len(turns) > 20:
            return MemoryPriority.MEDIUM
        else:
            return MemoryPriority.LOW
    
    def _extract_tags(self, text: str) -> List[str]:
        """Extract relevant tags from text"""
        # Simple keyword extraction (can be improved with TF-IDF)
        import re
        words = re.findall(r'\b[A-Z][a-z]+\b', text)  # Capitalized words
        return list(set(words))[:10]
    
    async def periodic_consolidation(self, interval_minutes: int = 30):
        """
        Run periodic consolidation
        
        Args:
            interval_minutes: Minutes between consolidations
        """
        print(f"⏰ Starting periodic consolidation (every {interval_minutes} min)")
        
        while True:
            await asyncio.sleep(interval_minutes * 60)
            
            if len(self.working_memory) > 0:
                print("\n⏰ Periodic consolidation triggered")
                await self.consolidate(min_turns=5, force=True)
    
    def get_recent_memories(self, count: int = 10) -> List[Memory]:
        """Get most recent memories"""
        return sorted(
            self.long_term_memory,
            key=lambda m: m.created_at,
            reverse=True
        )[:count]
    
    def search_memories(self, query: str) -> List[Memory]:
        """Search memories by content"""
        query_lower = query.lower()
        return [
            m for m in self.long_term_memory
            if query_lower in m.content.lower() or any(query_lower in tag.lower() for tag in m.tags)
        ]


# Example usage
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     🧠 JARVIS MEMORY CONSOLIDATION DEMO 🧠      ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_memory():
        # Create consolidator
        consolidator = MemoryConsolidator()
        
        # Simulate conversation
        print("\n💭 Simulating conversation...")
        conversations = [
            ("Who are you?", "I'm JARVIS, Tony Stark's AI assistant."),
            ("What is the Arc Reactor?", "The Arc Reactor is a clean energy source created by Tony Stark and his father Howard."),
            ("Tell me about Iron Man", "Iron Man is the superhero identity of Tony Stark, powered by his advanced armor suits."),
            ("How many Iron Man suits are there?", "Tony Stark has created over 50 different Iron Man suit models."),
            ("What's your favorite suit?", "The Mark 42 is particularly impressive with its modular design."),
        ]
        
        for user_msg, assistant_msg in conversations:
            consolidator.add_conversation_turn(user_msg, assistant_msg)
            print(f"  User: {user_msg}")
            print(f"  JARVIS: {assistant_msg}")
        
        # Consolidate
        print("\n🧠 Testing consolidation...")
        stats = await consolidator.consolidate(min_turns=3, force=True)
        
        print(f"\n✅ Consolidation stats:")
        for key, value in stats.items():
            print(f"   {key}: {value}")
        
        # Check memories
        print(f"\n📚 Long-term memories: {len(consolidator.long_term_memory)}")
        for memory in consolidator.get_recent_memories(5):
            print(f"\n  Memory ID: {memory.id}")
            print(f"  Type: {memory.memory_type.value}")
            print(f"  Priority: {memory.priority.value}")
            print(f"  Content: {memory.content[:100]}...")
            print(f"  Tags: {', '.join(memory.tags[:5])}")
    
    asyncio.run(test_memory())
