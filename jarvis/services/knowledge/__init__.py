"""Knowledge services module"""
from .semantic_search import SemanticSearchEngine, EmbeddingsGenerator, VectorStore, SearchResult
from .knowledge_graph import KnowledgeGraph, Entity, Relationship, EntityType, RelationType
from .rag import RAGPipeline, DocumentChunker, Document, Chunk, RAGResponse
from .documents import (
    DocumentExtractor,
    DocumentIndexer,
    WatchedIndexer,
    OCREngine,
    SmartDocumentExtractor,
    ExtractedDocument
)
from .qa import QuestionAnsweringSystem, QuestionAnalyzer, AnswerExtractor, Question, Answer, QuestionType
from .memory import MemoryConsolidator, ConversationSummarizer, FactExtractor, Memory, ConversationTurn, MemoryType
from .nlp import NERPipeline, NamedEntityRecognizer, EntityLinker, Entity as NLPEntity, LinkedEntity, EntityCategory
from .topics import TopicDetectionPipeline, BERTopicModeler, LDATopicModeler, Topic, DocumentTopic

__all__ = [
    # Semantic Search
    'SemanticSearchEngine',
    'EmbeddingsGenerator',
    'VectorStore',
    'SearchResult',
    
    # Knowledge Graph
    'KnowledgeGraph',
    'Entity',
    'Relationship',
    'EntityType',
    'RelationType',
    
    # RAG
    'RAGPipeline',
    'DocumentChunker',
    'Document',
    'Chunk',
    'RAGResponse',
    
    # Documents
    'DocumentExtractor',
    'DocumentIndexer',
    'WatchedIndexer',
    'OCREngine',
    'SmartDocumentExtractor',
    'ExtractedDocument',
    
    # Q&A
    'QuestionAnsweringSystem',
    'QuestionAnalyzer',
    'AnswerExtractor',
    'Question',
    'Answer',
    'QuestionType',
    
    # Memory
    'MemoryConsolidator',
    'ConversationSummarizer',
    'FactExtractor',
    'Memory',
    'ConversationTurn',
    'MemoryType',
    
    # NLP
    'NERPipeline',
    'NamedEntityRecognizer',
    'EntityLinker',
    'NLPEntity',
    'LinkedEntity',
    'EntityCategory',
    
    # Topics
    'TopicDetectionPipeline',
    'BERTopicModeler',
    'LDATopicModeler',
    'Topic',
    'DocumentTopic',
]
