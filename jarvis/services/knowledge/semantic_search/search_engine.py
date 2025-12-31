"""
🔍 JARVIS Semantic Search Engine
Find information by meaning using vector embeddings
"""

import os
import numpy as np
from typing import List, Dict, Optional, Tuple, Any
from dataclasses import dataclass
import asyncio


@dataclass
class SearchResult:
    """Semantic search result"""
    id: str
    content: str
    score: float
    metadata: Dict[str, Any]


class EmbeddingsGenerator:
    """
    Generate text embeddings using Sentence Transformers
    
    Features:
    - Multiple model support
    - Batch processing
    - GPU acceleration
    - Multi-lingual support
    """
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize embeddings generator
        
        Args:
            model_name: Sentence Transformer model
                - all-MiniLM-L6-v2: Fast, good quality (default)
                - all-mpnet-base-v2: Better quality, slower
                - multi-qa-mpnet-base-dot-v1: Optimized for Q&A
                - paraphrase-multilingual-MiniLM-L12-v2: Multi-lingual
        """
        self.model_name = model_name
        self.model = None
        self.dimension = None
        
        print(f"🔍 Embeddings Generator initialized (model: {model_name})")
    
    def load_model(self):
        """Load Sentence Transformer model"""
        try:
            from sentence_transformers import SentenceTransformer
            
            print(f"📥 Loading model: {self.model_name}...")
            self.model = SentenceTransformer(self.model_name)
            
            # Get embedding dimension
            self.dimension = self.model.get_sentence_embedding_dimension()
            
            print(f"✅ Model loaded (dimension: {self.dimension})")
        
        except ImportError:
            print("❌ sentence-transformers not installed")
            print("   Run: pip install sentence-transformers")
            raise
        except Exception as e:
            print(f"❌ Failed to load model: {e}")
            raise
    
    def encode(
        self,
        texts: List[str],
        batch_size: int = 32,
        show_progress: bool = False
    ) -> np.ndarray:
        """
        Generate embeddings for texts
        
        Args:
            texts: List of texts to embed
            batch_size: Batch size for processing
            show_progress: Show progress bar
        
        Returns:
            numpy array of embeddings
        """
        if not self.model:
            self.load_model()
        
        try:
            embeddings = self.model.encode(
                texts,
                batch_size=batch_size,
                show_progress_bar=show_progress,
                convert_to_numpy=True
            )
            
            return embeddings
        
        except Exception as e:
            print(f"❌ Encoding failed: {e}")
            raise
    
    def encode_single(self, text: str) -> np.ndarray:
        """Encode a single text"""
        return self.encode([text])[0]
    
    async def encode_async(
        self,
        texts: List[str],
        batch_size: int = 32
    ) -> np.ndarray:
        """Async encoding"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None,
            self.encode,
            texts,
            batch_size
        )


class VectorStore:
    """
    Vector database using Qdrant
    
    Features:
    - Fast similarity search
    - Metadata filtering
    - Persistent storage
    - Hybrid search (vector + keyword)
    """
    
    def __init__(
        self,
        collection_name: str = "jarvis_knowledge",
        url: str = "http://localhost:6333",
        dimension: int = 384
    ):
        """
        Initialize vector store
        
        Args:
            collection_name: Name of collection
            url: Qdrant server URL
            dimension: Vector dimension
        """
        self.collection_name = collection_name
        self.url = url
        self.dimension = dimension
        self.client = None
        
        print(f"💾 Vector Store initialized")
        print(f"   Collection: {collection_name}")
        print(f"   URL: {url}")
    
    def connect(self):
        """Connect to Qdrant"""
        try:
            from qdrant_client import QdrantClient
            from qdrant_client.models import Distance, VectorParams
            
            print(f"🔗 Connecting to Qdrant at {self.url}...")
            self.client = QdrantClient(url=self.url)
            
            # Create collection if not exists
            collections = self.client.get_collections().collections
            collection_names = [c.name for c in collections]
            
            if self.collection_name not in collection_names:
                print(f"📁 Creating collection: {self.collection_name}")
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=self.dimension,
                        distance=Distance.COSINE
                    )
                )
            
            print(f"✅ Connected to Qdrant")
        
        except ImportError:
            print("❌ qdrant-client not installed")
            print("   Run: pip install qdrant-client")
            raise
        except Exception as e:
            print(f"❌ Connection failed: {e}")
            print("   Make sure Qdrant is running:")
            print("   docker run -p 6333:6333 qdrant/qdrant")
            raise
    
    def add(
        self,
        ids: List[str],
        vectors: np.ndarray,
        texts: List[str],
        metadata: Optional[List[Dict]] = None
    ):
        """
        Add vectors to store
        
        Args:
            ids: Unique IDs for vectors
            vectors: Vector embeddings
            texts: Original texts
            metadata: Optional metadata for each vector
        """
        if not self.client:
            self.connect()
        
        from qdrant_client.models import PointStruct
        
        metadata = metadata or [{} for _ in ids]
        
        # Create points
        points = []
        for i, (id, vector, text, meta) in enumerate(zip(ids, vectors, texts, metadata)):
            payload = {
                "text": text,
                **meta
            }
            points.append(
                PointStruct(
                    id=id if isinstance(id, int) else hash(id) % (2**63),
                    vector=vector.tolist(),
                    payload=payload
                )
            )
        
        # Upload points
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )
        
        print(f"✅ Added {len(points)} vectors to store")
    
    def search(
        self,
        query_vector: np.ndarray,
        top_k: int = 5,
        filter: Optional[Dict] = None
    ) -> List[SearchResult]:
        """
        Search for similar vectors
        
        Args:
            query_vector: Query embedding
            top_k: Number of results
            filter: Optional metadata filter
        
        Returns:
            List of search results
        """
        if not self.client:
            self.connect()
        
        # Search
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector.tolist(),
            limit=top_k,
            query_filter=filter
        )
        
        # Format results
        search_results = []
        for result in results:
            search_results.append(SearchResult(
                id=str(result.id),
                content=result.payload.get("text", ""),
                score=result.score,
                metadata={k: v for k, v in result.payload.items() if k != "text"}
            ))
        
        return search_results
    
    def delete(self, ids: List[str]):
        """Delete vectors by ID"""
        if not self.client:
            self.connect()
        
        self.client.delete(
            collection_name=self.collection_name,
            points_selector=ids
        )
        
        print(f"✅ Deleted {len(ids)} vectors")
    
    def count(self) -> int:
        """Get total number of vectors"""
        if not self.client:
            self.connect()
        
        info = self.client.get_collection(self.collection_name)
        return info.points_count


class SemanticSearchEngine:
    """
    Complete semantic search engine
    
    Combines embeddings generation and vector search
    """
    
    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2",
        collection_name: str = "jarvis_knowledge",
        qdrant_url: str = "http://localhost:6333"
    ):
        """Initialize semantic search engine"""
        # Initialize components
        self.embeddings = EmbeddingsGenerator(model_name)
        self.embeddings.load_model()
        
        self.vector_store = VectorStore(
            collection_name=collection_name,
            url=qdrant_url,
            dimension=self.embeddings.dimension
        )
        
        print(f"🔍 Semantic Search Engine ready!")
    
    def index_documents(
        self,
        documents: List[str],
        ids: Optional[List[str]] = None,
        metadata: Optional[List[Dict]] = None,
        batch_size: int = 32
    ):
        """
        Index documents for search
        
        Args:
            documents: List of documents to index
            ids: Optional document IDs
            metadata: Optional metadata
            batch_size: Batch size for encoding
        """
        print(f"📊 Indexing {len(documents)} documents...")
        
        # Generate IDs if not provided
        if ids is None:
            ids = [str(i) for i in range(len(documents))]
        
        # Generate embeddings
        embeddings = self.embeddings.encode(
            documents,
            batch_size=batch_size,
            show_progress=True
        )
        
        # Add to vector store
        self.vector_store.add(
            ids=ids,
            vectors=embeddings,
            texts=documents,
            metadata=metadata
        )
        
        print(f"✅ Indexed {len(documents)} documents")
    
    def search(
        self,
        query: str,
        top_k: int = 5,
        filter: Optional[Dict] = None
    ) -> List[SearchResult]:
        """
        Search for documents
        
        Args:
            query: Search query
            top_k: Number of results
            filter: Optional metadata filter
        
        Returns:
            List of search results
        """
        # Generate query embedding
        query_vector = self.embeddings.encode_single(query)
        
        # Search
        results = self.vector_store.search(
            query_vector=query_vector,
            top_k=top_k,
            filter=filter
        )
        
        return results
    
    async def search_async(
        self,
        query: str,
        top_k: int = 5,
        filter: Optional[Dict] = None
    ) -> List[SearchResult]:
        """Async search"""
        query_vector = self.embeddings.encode_single(query)
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None,
            self.vector_store.search,
            query_vector,
            top_k,
            filter
        )


# Example usage and testing
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║    🔍 JARVIS SEMANTIC SEARCH ENGINE TESTER 🔍   ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Sample documents
    documents = [
        "JARVIS is an AI assistant created by Tony Stark",
        "The Arc Reactor powers Iron Man's suit",
        "Pepper Potts is the CEO of Stark Industries",
        "The Avengers are Earth's mightiest heroes",
        "Vibranium is the strongest metal in the Marvel universe",
        "Machine learning is a subset of artificial intelligence",
        "Python is a popular programming language for AI",
        "Neural networks are inspired by the human brain"
    ]
    
    print(f"\n📚 Sample Knowledge Base ({len(documents)} documents)\n")
    
    try:
        # Create search engine
        engine = SemanticSearchEngine(
            model_name="all-MiniLM-L6-v2",
            collection_name="test_jarvis"
        )
        
        # Index documents
        engine.index_documents(documents)
        
        # Test searches
        test_queries = [
            "Who created JARVIS?",
            "What powers Iron Man?",
            "Tell me about artificial intelligence",
        ]
        
        print("\n🧪 Testing Semantic Search:\n")
        print("=" * 60)
        
        for query in test_queries:
            print(f"\n🔍 Query: '{query}'")
            print("-" * 60)
            
            results = engine.search(query, top_k=3)
            
            for i, result in enumerate(results, 1):
                print(f"\n{i}. Score: {result.score:.4f}")
                print(f"   {result.content}")
        
        print("\n" + "=" * 60)
        print("\n✅ Semantic search test complete!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Make sure Qdrant is running:")
        print("   docker run -p 6333:6333 qdrant/qdrant")
