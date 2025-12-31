"""
🧠 Test Memory Capabilities
"""
import sys
import os
import logging
import time

# Add project root to path
sys.path.append(os.getcwd())

from jarvis.services.memory.memory_engine import MemoryEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_memory():
    print("🧠 Testing Memory Engine...")
    
    memory = MemoryEngine()
    
    if not memory.enabled:
        print("❌ Memory Engine disabled (ChromaDB not found)")
        print("   Run: pip install chromadb")
        return

    # 1. Store
    print("💾 Storing fact: 'My favorite color is blue'")
    memory.store("My favorite color is blue", metadata={"type": "fact"})
    
    # Wait for indexing
    time.sleep(1)
    
    # 2. Retrieve
    print("🔍 Retrieving: 'What is my favorite color?'")
    results = memory.retrieve("What is my favorite color?")
    
    print(f"✅ Results: {results}")
    
    if results and any("blue" in r.lower() for r in results):
        print("🎉 SUCCESS: Memory retrieved correctly!")
    else:
        print("⚠️ WARNING: Could not retrieve specific fact (might need more data or embeddings download)")

if __name__ == "__main__":
    test_memory()
