"""
🎯 JARVIS RAG (Retrieval Augmented Generation) System
Answer questions using custom knowledge bases
"""

import os
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
import asyncio


@dataclass
class Document:
    """Document for RAG"""
    id: str
    content: str
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class Chunk:
    """Document chunk"""
    id: str
    document_id: str
    content: str
    chunk_index: int
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class RAGResponse:
    """RAG system response"""
    answer: str
    sources: List[Dict[str, any]]
    confidence: float
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class DocumentChunker:
    """
    Split documents into chunks for better retrieval
    
    Strategies:
    - Fixed size chunking
    - Sentence-based chunking
    - Semantic chunking
    - Paragraph-based chunking
    """
    
    def __init__(
        self,
        chunk_size: int = 512,
        chunk_overlap: int = 50,
        strategy: str = "sentences"
    ):
        """
        Initialize document chunker
        
        Args:
            chunk_size: Target chunk size in characters
            chunk_overlap: Overlap between chunks
            strategy: Chunking strategy (fixed, sentences, paragraphs)
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.strategy = strategy
        
        print(f"✂️  Document Chunker initialized")
        print(f"   Strategy: {strategy}")
        print(f"   Chunk size: {chunk_size}")
        print(f"   Overlap: {chunk_overlap}")
    
    def chunk_document(self, document: Document) -> List[Chunk]:
        """
        Split document into chunks
        
        Args:
            document: Document to chunk
        
        Returns:
            List of chunks
        """
        if self.strategy == "fixed":
            return self._chunk_fixed_size(document)
        elif self.strategy == "sentences":
            return self._chunk_sentences(document)
        elif self.strategy == "paragraphs":
            return self._chunk_paragraphs(document)
        else:
            return self._chunk_fixed_size(document)
    
    def _chunk_fixed_size(self, document: Document) -> List[Chunk]:
        """Chunk by fixed character count"""
        chunks = []
        text = document.content
        
        start = 0
        chunk_index = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            chunks.append(Chunk(
                id=f"{document.id}_chunk_{chunk_index}",
                document_id=document.id,
                content=chunk_text,
                chunk_index=chunk_index,
                metadata=document.metadata
            ))
            
            start = end - self.chunk_overlap
            chunk_index += 1
        
        return chunks
    
    def _chunk_sentences(self, document: Document) -> List[Chunk]:
        """Chunk by sentences"""
        # Simple sentence splitting (can be improved with spaCy/NLTK)
        import re
        sentences = re.split(r'[.!?]+', document.content)
        
        chunks = []
        current_chunk = ""
        chunk_index = 0
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            
            if len(current_chunk) + len(sentence) < self.chunk_size:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(Chunk(
                        id=f"{document.id}_chunk_{chunk_index}",
                        document_id=document.id,
                        content=current_chunk.strip(),
                        chunk_index=chunk_index,
                        metadata=document.metadata
                    ))
                    chunk_index += 1
                
                current_chunk = sentence + ". "
        
        # Add last chunk
        if current_chunk:
            chunks.append(Chunk(
                id=f"{document.id}_chunk_{chunk_index}",
                document_id=document.id,
                content=current_chunk.strip(),
                chunk_index=chunk_index,
                metadata=document.metadata
            ))
        
        return chunks
    
    def _chunk_paragraphs(self, document: Document) -> List[Chunk]:
        """Chunk by paragraphs"""
        paragraphs = document.content.split('\n\n')
        
        chunks = []
        current_chunk = ""
        chunk_index = 0
        
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            if len(current_chunk) + len(para) < self.chunk_size:
                current_chunk += para + "\n\n"
            else:
                if current_chunk:
                    chunks.append(Chunk(
                        id=f"{document.id}_chunk_{chunk_index}",
                        document_id=document.id,
                        content=current_chunk.strip(),
                        chunk_index=chunk_index,
                        metadata=document.metadata
                    ))
                    chunk_index += 1
                
                current_chunk = para + "\n\n"
        
        # Add last chunk
        if current_chunk:
            chunks.append(Chunk(
                id=f"{document.id}_chunk_{chunk_index}",
                document_id=document.id,
                content=current_chunk.strip(),
                chunk_index=chunk_index,
                metadata=document.metadata
            ))
        
        return chunks


class RAGPipeline:
    """
    Complete RAG pipeline
    
    Steps:
    1. Chunk documents
    2. Generate embeddings
    3. Store in vector database
    4. Retrieve relevant chunks for query
    5. Generate answer with LLM
    """
    
    def __init__(
        self,
        search_engine=None,
        llm_manager=None,
        chunk_size: int = 512,
        top_k: int = 5
    ):
        """
        Initialize RAG pipeline
        
        Args:
            search_engine: Semantic search engine
            llm_manager: LLM manager for generation
            chunk_size: Document chunk size
            top_k: Number of chunks to retrieve
        """
        self.search_engine = search_engine
        self.llm_manager = llm_manager
        self.chunker = DocumentChunker(chunk_size=chunk_size)
        self.top_k = top_k
        
        print(f"🎯 RAG Pipeline initialized")
        print(f"   Chunk size: {chunk_size}")
        print(f"   Top-K retrieval: {top_k}")
    
    def index_documents(self, documents: List[Document]):
        """
        Index documents for RAG
        
        Args:
            documents: List of documents to index
        """
        print(f"📚 Indexing {len(documents)} documents...")
        
        all_chunks = []
        chunk_ids = []
        chunk_texts = []
        chunk_metadata = []
        
        # Chunk all documents
        for doc in documents:
            chunks = self.chunker.chunk_document(doc)
            all_chunks.extend(chunks)
        
        # Prepare for indexing
        for chunk in all_chunks:
            chunk_ids.append(chunk.id)
            chunk_texts.append(chunk.content)
            chunk_metadata.append({
                'document_id': chunk.document_id,
                'chunk_index': chunk.chunk_index,
                **chunk.metadata
            })
        
        # Index chunks
        if self.search_engine:
            self.search_engine.index_documents(
                documents=chunk_texts,
                ids=chunk_ids,
                metadata=chunk_metadata
            )
        
        print(f"✅ Indexed {len(all_chunks)} chunks from {len(documents)} documents")
    
    async def query(
        self,
        question: str,
        top_k: Optional[int] = None,
        include_sources: bool = True
    ) -> RAGResponse:
        """
        Answer question using RAG
        
        Args:
            question: User question
            top_k: Number of chunks to retrieve
            include_sources: Include source citations
        
        Returns:
            RAG response with answer and sources
        """
        top_k = top_k or self.top_k
        
        print(f"🔍 Retrieving relevant information...")
        
        # Step 1: Retrieve relevant chunks
        if self.search_engine:
            results = self.search_engine.search(question, top_k=top_k)
        else:
            print("⚠️  No search engine configured")
            results = []
        
        if not results:
            return RAGResponse(
                answer="I don't have enough information to answer that question.",
                sources=[],
                confidence=0.0
            )
        
        # Step 2: Build context from retrieved chunks
        context_parts = []
        sources = []
        
        for i, result in enumerate(results, 1):
            context_parts.append(f"[{i}] {result.content}")
            sources.append({
                'id': result.id,
                'content': result.content[:200] + "...",
                'score': result.score,
                'metadata': result.metadata
            })
        
        context = "\n\n".join(context_parts)
        
        # Step 3: Generate answer with LLM
        print(f"🤖 Generating answer...")
        
        if self.llm_manager:
            answer = await self._generate_answer(question, context, sources)
            confidence = self._calculate_confidence(results)
        else:
            answer = f"Based on the retrieved information:\n\n{context}"
            confidence = 0.5
        
        return RAGResponse(
            answer=answer,
            sources=sources if include_sources else [],
            confidence=confidence
        )
    
    async def _generate_answer(
        self,
        question: str,
        context: str,
        sources: List[Dict]
    ) -> str:
        """Generate answer using LLM"""
        from packages.core.llm_manager import Message
        
        system_prompt = """You are JARVIS, Tony Stark's AI assistant. Answer questions based ONLY on the provided context.

Rules:
1. Use only information from the context
2. If the context doesn't contain the answer, say so
3. Be concise and accurate
4. Cite sources using [number] notation
5. If uncertain, express it clearly"""

        user_prompt = f"""Context:
{context}

Question: {question}

Answer the question based on the context above. Cite sources using [1], [2], etc."""

        messages = [
            Message(role="system", content=system_prompt),
            Message(role="user", content=user_prompt)
        ]
        
        response = await self.llm_manager.generate(messages)
        return response.content
    
    def _calculate_confidence(self, results: List) -> float:
        """Calculate confidence based on retrieval scores"""
        if not results:
            return 0.0
        
        # Average of top 3 scores
        top_scores = [r.score for r in results[:3]]
        return sum(top_scores) / len(top_scores)


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║         🎯 JARVIS RAG SYSTEM TESTER 🎯          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_rag():
        # Sample documents
        documents = [
            Document(
                id="doc1",
                content="""JARVIS (Just A Rather Very Intelligent System) is an AI assistant 
                created by Tony Stark. JARVIS was first introduced in Iron Man (2008) and 
                serves as Tony's digital assistant, managing his technology and providing 
                tactical support.""",
                metadata={"source": "Marvel Wiki", "topic": "JARVIS"}
            ),
            Document(
                id="doc2",
                content="""The Arc Reactor is a power source designed by Tony Stark and 
                his father Howard Stark. It was originally designed for Stark Industries' 
                headquarters but was miniaturized by Tony to power his Iron Man suit and 
                keep shrapnel from reaching his heart.""",
                metadata={"source": "Marvel Wiki", "topic": "Arc Reactor"}
            ),
            Document(
                id="doc3",
                content="""Tony Stark is a genius inventor and billionaire industrialist. 
                He is the CEO of Stark Industries and the superhero known as Iron Man. 
                After being captured by terrorists, he built the first Iron Man suit to 
                escape and continued to refine the technology.""",
                metadata={"source": "Marvel Wiki", "topic": "Tony Stark"}
            )
        ]
        
        # Create RAG pipeline (without actual search engine for demo)
        rag = RAGPipeline(chunk_size=300, top_k=3)
        
        # Test chunking
        print("\n✂️  Testing Document Chunking:\n")
        for doc in documents:
            chunks = rag.chunker.chunk_document(doc)
            print(f"Document {doc.id}: {len(chunks)} chunks")
            for chunk in chunks[:1]:  # Show first chunk
                print(f"  Chunk 0: {chunk.content[:100]}...")
        
        print("\n✅ RAG pipeline components ready!")
        print("\n💡 To use with actual search:")
        print("   1. Set up Qdrant vector database")
        print("   2. Initialize semantic search engine")
        print("   3. Configure LLM manager (Gemini)")
        print("   4. Index documents and query!")
    
    asyncio.run(test_rag())
