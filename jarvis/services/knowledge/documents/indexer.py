"""
🔍 JARVIS Document Indexer
Automatically index documents into vector database
"""

import os
from typing import List, Optional, Dict
from pathlib import Path
import asyncio


class DocumentIndexer:
    """
    Automatically index documents for semantic search
    
    Features:
    - Batch processing
    - Automatic chunking
    - Embedding generation
    - Vector storage
    - Metadata tracking
    """
    
    def __init__(
        self,
        extractor=None,
        rag_pipeline=None,
        batch_size: int = 10
    ):
        """
        Initialize document indexer
        
        Args:
            extractor: Document extractor
            rag_pipeline: RAG pipeline for indexing
            batch_size: Number of documents to process at once
        """
        self.extractor = extractor
        self.rag_pipeline = rag_pipeline
        self.batch_size = batch_size
        
        print("🔍 Document Indexer initialized")
        print(f"   Batch size: {batch_size}")
    
    def index_file(self, file_path: str) -> bool:
        """
        Index a single file
        
        Args:
            file_path: Path to file
        
        Returns:
            Success status
        """
        try:
            print(f"📄 Indexing: {file_path}")
            
            # Extract content
            if self.extractor:
                extracted = self.extractor.extract(file_path)
            else:
                print("⚠️  No extractor configured")
                return False
            
            # Create document for RAG
            from services.knowledge.rag import Document
            
            doc = Document(
                id=Path(file_path).stem,
                content=extracted.content,
                metadata={
                    **extracted.metadata,
                    'file_path': file_path,
                    'file_type': extracted.file_type
                }
            )
            
            # Index through RAG pipeline
            if self.rag_pipeline:
                self.rag_pipeline.index_documents([doc])
            else:
                print("⚠️  No RAG pipeline configured")
                return False
            
            print(f"✅ Indexed: {file_path}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to index {file_path}: {e}")
            return False
    
    def index_directory(
        self,
        directory: str,
        recursive: bool = True,
        file_types: Optional[List[str]] = None
    ) -> Dict[str, int]:
        """
        Index all files in a directory
        
        Args:
            directory: Directory path
            recursive: Search subdirectories
            file_types: List of file extensions (e.g., ['.pdf', '.txt'])
        
        Returns:
            Statistics (success, failed)
        """
        print(f"📁 Indexing directory: {directory}")
        print(f"   Recursive: {recursive}")
        
        # Default file types
        if file_types is None:
            file_types = ['.pdf', '.docx', '.txt', '.md', '.html']
        
        # Find all files
        dir_path = Path(directory)
        
        if recursive:
            files = [
                str(f) for f in dir_path.rglob('*')
                if f.is_file() and f.suffix.lower() in file_types
            ]
        else:
            files = [
                str(f) for f in dir_path.glob('*')
                if f.is_file() and f.suffix.lower() in file_types
            ]
        
        print(f"📚 Found {len(files)} files")
        
        # Index in batches
        stats = {'success': 0, 'failed': 0}
        
        for i in range(0, len(files), self.batch_size):
            batch = files[i:i + self.batch_size]
            print(f"\n📦 Processing batch {i // self.batch_size + 1}/{(len(files) - 1) // self.batch_size + 1}")
            
            for file_path in batch:
                if self.index_file(file_path):
                    stats['success'] += 1
                else:
                    stats['failed'] += 1
        
        print(f"\n✅ Indexing complete!")
        print(f"   Success: {stats['success']}")
        print(f"   Failed: {stats['failed']}")
        
        return stats
    
    def index_files(self, file_paths: List[str]) -> Dict[str, int]:
        """
        Index multiple specific files
        
        Args:
            file_paths: List of file paths
        
        Returns:
            Statistics (success, failed)
        """
        print(f"📚 Indexing {len(file_paths)} files...")
        
        stats = {'success': 0, 'failed': 0}
        
        for file_path in file_paths:
            if self.index_file(file_path):
                stats['success'] += 1
            else:
                stats['failed'] += 1
        
        print(f"\n✅ Indexing complete!")
        print(f"   Success: {stats['success']}")
        print(f"   Failed: {stats['failed']}")
        
        return stats


class WatchedIndexer:
    """
    Watch directories and auto-index new files
    
    Use for continuous indexing of incoming documents
    """
    
    def __init__(
        self,
        indexer: DocumentIndexer,
        watch_directories: List[str],
        file_types: Optional[List[str]] = None
    ):
        """
        Initialize watched indexer
        
        Args:
            indexer: Document indexer
            watch_directories: Directories to watch
            file_types: File types to index
        """
        self.indexer = indexer
        self.watch_directories = watch_directories
        self.file_types = file_types or ['.pdf', '.docx', '.txt', '.md', '.html']
        self.indexed_files = set()
        
        print("👁️  Watched Indexer initialized")
        print(f"   Watching: {watch_directories}")
        print(f"   File types: {file_types}")
    
    async def start_watching(self):
        """Start watching directories for new files"""
        print("👁️  Starting file watcher...")
        
        try:
            from watchdog.observers import Observer
            from watchdog.events import FileSystemEventHandler
            
            class IndexHandler(FileSystemEventHandler):
                def __init__(self, parent):
                    self.parent = parent
                
                def on_created(self, event):
                    if not event.is_directory:
                        file_path = event.src_path
                        if Path(file_path).suffix.lower() in self.parent.file_types:
                            if file_path not in self.parent.indexed_files:
                                print(f"\n🆕 New file detected: {file_path}")
                                if self.parent.indexer.index_file(file_path):
                                    self.parent.indexed_files.add(file_path)
            
            observer = Observer()
            handler = IndexHandler(self)
            
            for directory in self.watch_directories:
                observer.schedule(handler, directory, recursive=True)
            
            observer.start()
            print("✅ File watcher started!")
            
            # Keep running
            try:
                while True:
                    await asyncio.sleep(1)
            except KeyboardInterrupt:
                observer.stop()
                print("\n👋 Stopping file watcher...")
            
            observer.join()
            
        except ImportError:
            print("⚠️  watchdog not installed. Run: pip install watchdog")
            print("   Falling back to polling mode...")
            await self._poll_directories()
    
    async def _poll_directories(self):
        """Fallback polling mode"""
        print("🔄 Starting polling mode (checking every 10 seconds)...")
        
        while True:
            for directory in self.watch_directories:
                for file_path in Path(directory).rglob('*'):
                    if file_path.is_file() and file_path.suffix.lower() in self.file_types:
                        file_str = str(file_path)
                        if file_str not in self.indexed_files:
                            print(f"\n🆕 New file detected: {file_str}")
                            if self.indexer.index_file(file_str):
                                self.indexed_files.add(file_str)
            
            await asyncio.sleep(10)


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║        🔍 JARVIS DOCUMENT INDEXER DEMO 🔍       ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create indexer
    indexer = DocumentIndexer(batch_size=5)
    
    print("\n✅ Document indexer ready!")
    print("\n💡 Usage:")
    print("   # Index single file")
    print("   indexer.index_file('path/to/document.pdf')")
    print("\n   # Index directory")
    print("   indexer.index_directory('path/to/docs/', recursive=True)")
    print("\n   # Index specific files")
    print("   indexer.index_files(['doc1.pdf', 'doc2.txt'])")
    print("\n   # Watch directory for new files")
    print("   watcher = WatchedIndexer(indexer, ['path/to/watch/'])")
    print("   await watcher.start_watching()")
