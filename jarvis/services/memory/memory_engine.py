"""
🧠 Memory Engine
Long-term memory storage using ChromaDB (Vector Database)
"""

import logging
import os
import uuid
import datetime
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)

try:
    import chromadb
    HAS_CHROMA = True
except ImportError:
    HAS_CHROMA = False

class MemoryEngine:
    """
    Handles storage and retrieval of semantic memories
    """
    
    def __init__(self, persistence_path="./jarvis_memory"):
        self.enabled = HAS_CHROMA
        if not self.enabled:
            logger.warning("⚠️ ChromaDB not found. Memory disabled. (pip install chromadb)")
            return

        try:
            # Initialize persistent client
            self.client = chromadb.PersistentClient(path=persistence_path)
            
            # Get or create collection
            self.collection = self.client.get_or_create_collection(
                name="jarvis_memories",
                metadata={"hnsw:space": "cosine"}
            )
            logger.info(f"🧠 Memory Engine initialized at {persistence_path}")
            
        except Exception as e:
            logger.error(f"❌ Failed to init Memory Engine: {e}")
            self.enabled = False

    def store(self, text: str, metadata: Optional[Dict] = None):
        """
        Store a text memory with metadata
        """
        if not self.enabled: return
        
        if metadata is None: metadata = {}
        metadata['timestamp'] = str(datetime.datetime.now())
        
        try:
            self.collection.add(
                documents=[text],
                metadatas=[metadata],
                ids=[str(uuid.uuid4())]
            )
            logger.info(f"💾 Memory stored: '{text[:50]}...'")
        except Exception as e:
            logger.error(f"❌ Failed to store memory: {e}")

    def retrieve(self, query: str, n_results: int = 3) -> List[str]:
        """
        Retrieve relevant memories for a query
        """
        if not self.enabled: return []
        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            # results['documents'] is a list of lists (one per query)
            if results and results['documents']:
                return results['documents'][0]
            return []
            
        except Exception as e:
            logger.error(f"❌ Failed to retrieve memory: {e}")
            return []

    def extract_facts(self, text: str) -> List[str]:
        """
        Placeholder: In the future, use LLM to extract facts from text
        For now, we just store the raw text if it looks important
        """
        # Simple heuristic: sentences with "my" or "I am" might be personal facts
        if "my" in text.lower() or "i am" in text.lower() or "remember" in text.lower():
            return [text]
        return []
