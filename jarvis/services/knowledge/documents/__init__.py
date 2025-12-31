"""Document processing module"""
from .extractors import (
    DocumentExtractor,
    PDFExtractor,
    DOCXExtractor,
    TextExtractor,
    MarkdownExtractor,
    HTMLExtractor,
    ExtractedDocument
)
from .indexer import DocumentIndexer, WatchedIndexer
from .ocr import OCREngine, SmartDocumentExtractor

__all__ = [
    'DocumentExtractor',
    'PDFExtractor',
    'DOCXExtractor',
    'TextExtractor',
    'MarkdownExtractor',
    'HTMLExtractor',
    'ExtractedDocument',
    'DocumentIndexer',
    'WatchedIndexer',
    'OCREngine',
    'SmartDocumentExtractor'
]
