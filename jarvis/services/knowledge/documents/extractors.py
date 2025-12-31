"""
📄 JARVIS Document Extractors
Extract text from various file formats
"""

import os
from typing import Optional, Dict, List
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ExtractedDocument:
    """Extracted document content"""
    content: str
    metadata: Dict[str, any]
    file_path: str
    file_type: str
    page_count: Optional[int] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class PDFExtractor:
    """Extract text from PDF files"""
    
    def __init__(self):
        """Initialize PDF extractor"""
        try:
            import pypdf
            self.pypdf = pypdf
            self.available = True
            print("📕 PDF Extractor ready (pypdf)")
        except ImportError:
            self.pypdf = None
            self.available = False
            print("⚠️  pypdf not installed. Run: pip install pypdf")
    
    def extract(self, file_path: str) -> ExtractedDocument:
        """
        Extract text from PDF
        
        Args:
            file_path: Path to PDF file
        
        Returns:
            Extracted document
        """
        if not self.available:
            raise ImportError("pypdf not installed")
        
        print(f"📕 Extracting PDF: {file_path}")
        
        reader = self.pypdf.PdfReader(file_path)
        
        # Extract text from all pages
        text_parts = []
        for page_num, page in enumerate(reader.pages, 1):
            text = page.extract_text()
            if text.strip():
                text_parts.append(f"[Page {page_num}]\n{text}")
        
        content = "\n\n".join(text_parts)
        
        # Extract metadata
        metadata = {
            'title': reader.metadata.get('/Title', ''),
            'author': reader.metadata.get('/Author', ''),
            'subject': reader.metadata.get('/Subject', ''),
            'creator': reader.metadata.get('/Creator', ''),
        } if reader.metadata else {}
        
        print(f"✅ Extracted {len(reader.pages)} pages")
        
        return ExtractedDocument(
            content=content,
            metadata=metadata,
            file_path=file_path,
            file_type="pdf",
            page_count=len(reader.pages)
        )


class DOCXExtractor:
    """Extract text from DOCX files"""
    
    def __init__(self):
        """Initialize DOCX extractor"""
        try:
            import docx
            self.docx = docx
            self.available = True
            print("📘 DOCX Extractor ready (python-docx)")
        except ImportError:
            self.docx = None
            self.available = False
            print("⚠️  python-docx not installed. Run: pip install python-docx")
    
    def extract(self, file_path: str) -> ExtractedDocument:
        """
        Extract text from DOCX
        
        Args:
            file_path: Path to DOCX file
        
        Returns:
            Extracted document
        """
        if not self.available:
            raise ImportError("python-docx not installed")
        
        print(f"📘 Extracting DOCX: {file_path}")
        
        doc = self.docx.Document(file_path)
        
        # Extract paragraphs
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        content = "\n\n".join(paragraphs)
        
        # Extract metadata
        metadata = {
            'title': doc.core_properties.title or '',
            'author': doc.core_properties.author or '',
            'subject': doc.core_properties.subject or '',
            'created': str(doc.core_properties.created) if doc.core_properties.created else '',
            'modified': str(doc.core_properties.modified) if doc.core_properties.modified else '',
        }
        
        print(f"✅ Extracted {len(paragraphs)} paragraphs")
        
        return ExtractedDocument(
            content=content,
            metadata=metadata,
            file_path=file_path,
            file_type="docx"
        )


class TextExtractor:
    """Extract text from plain text files"""
    
    def __init__(self, encoding: str = "utf-8"):
        """
        Initialize text extractor
        
        Args:
            encoding: File encoding
        """
        self.encoding = encoding
        print(f"📄 Text Extractor ready (encoding: {encoding})")
    
    def extract(self, file_path: str) -> ExtractedDocument:
        """
        Extract text from text file
        
        Args:
            file_path: Path to text file
        
        Returns:
            Extracted document
        """
        print(f"📄 Extracting text: {file_path}")
        
        with open(file_path, 'r', encoding=self.encoding) as f:
            content = f.read()
        
        # Get file stats
        file_stat = os.stat(file_path)
        
        metadata = {
            'size': file_stat.st_size,
            'created': str(file_stat.st_ctime),
            'modified': str(file_stat.st_mtime),
        }
        
        print(f"✅ Extracted {len(content)} characters")
        
        return ExtractedDocument(
            content=content,
            metadata=metadata,
            file_path=file_path,
            file_type="text"
        )


class MarkdownExtractor:
    """Extract text from Markdown files"""
    
    def __init__(self, strip_markdown: bool = False):
        """
        Initialize Markdown extractor
        
        Args:
            strip_markdown: Remove markdown formatting
        """
        self.strip_markdown = strip_markdown
        print(f"📝 Markdown Extractor ready (strip: {strip_markdown})")
    
    def extract(self, file_path: str) -> ExtractedDocument:
        """
        Extract text from Markdown file
        
        Args:
            file_path: Path to Markdown file
        
        Returns:
            Extracted document
        """
        print(f"📝 Extracting Markdown: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if self.strip_markdown:
            # Simple markdown stripping (can be improved)
            import re
            # Remove headers
            content = re.sub(r'^#{1,6}\s+', '', content, flags=re.MULTILINE)
            # Remove bold/italic
            content = re.sub(r'\*\*(.+?)\*\*', r'\1', content)
            content = re.sub(r'\*(.+?)\*', r'\1', content)
            # Remove links
            content = re.sub(r'\[(.+?)\]\(.+?\)', r'\1', content)
            # Remove code blocks
            content = re.sub(r'```.*?```', '', content, flags=re.DOTALL)
            content = re.sub(r'`(.+?)`', r'\1', content)
        
        metadata = {
            'format': 'markdown',
            'size': os.path.getsize(file_path)
        }
        
        print(f"✅ Extracted {len(content)} characters")
        
        return ExtractedDocument(
            content=content,
            metadata=metadata,
            file_path=file_path,
            file_type="markdown"
        )


class HTMLExtractor:
    """Extract text from HTML files"""
    
    def __init__(self):
        """Initialize HTML extractor"""
        try:
            from bs4 import BeautifulSoup
            self.BeautifulSoup = BeautifulSoup
            self.available = True
            print("🌐 HTML Extractor ready (BeautifulSoup4)")
        except ImportError:
            self.BeautifulSoup = None
            self.available = False
            print("⚠️  beautifulsoup4 not installed. Run: pip install beautifulsoup4")
    
    def extract(self, file_path: str) -> ExtractedDocument:
        """
        Extract text from HTML file
        
        Args:
            file_path: Path to HTML file
        
        Returns:
            Extracted document
        """
        if not self.available:
            raise ImportError("beautifulsoup4 not installed")
        
        print(f"🌐 Extracting HTML: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            html = f.read()
        
        soup = self.BeautifulSoup(html, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        content = '\n'.join(chunk for chunk in chunks if chunk)
        
        # Extract metadata
        metadata = {
            'title': soup.title.string if soup.title else '',
        }
        
        # Get meta tags
        for meta in soup.find_all('meta'):
            if meta.get('name'):
                metadata[meta.get('name')] = meta.get('content', '')
        
        print(f"✅ Extracted {len(content)} characters")
        
        return ExtractedDocument(
            content=content,
            metadata=metadata,
            file_path=file_path,
            file_type="html"
        )


class DocumentExtractor:
    """
    Universal document extractor
    Automatically detects file type and extracts content
    """
    
    def __init__(self):
        """Initialize document extractor"""
        self.extractors = {
            '.pdf': PDFExtractor(),
            '.docx': DOCXExtractor(),
            '.doc': DOCXExtractor(),
            '.txt': TextExtractor(),
            '.md': MarkdownExtractor(),
            '.markdown': MarkdownExtractor(),
            '.html': HTMLExtractor(),
            '.htm': HTMLExtractor(),
        }
        
        print("📚 Universal Document Extractor ready")
        print(f"   Supported formats: {list(self.extractors.keys())}")
    
    def extract(self, file_path: str) -> ExtractedDocument:
        """
        Extract content from any supported file
        
        Args:
            file_path: Path to file
        
        Returns:
            Extracted document
        
        Raises:
            ValueError: If file type not supported
        """
        # Get file extension
        ext = Path(file_path).suffix.lower()
        
        if ext not in self.extractors:
            raise ValueError(f"Unsupported file type: {ext}")
        
        extractor = self.extractors[ext]
        
        if hasattr(extractor, 'available') and not extractor.available:
            raise ImportError(f"Extractor for {ext} not available (missing dependencies)")
        
        return extractor.extract(file_path)
    
    def extract_batch(self, file_paths: List[str]) -> List[ExtractedDocument]:
        """
        Extract multiple documents
        
        Args:
            file_paths: List of file paths
        
        Returns:
            List of extracted documents
        """
        print(f"📚 Extracting {len(file_paths)} documents...")
        
        documents = []
        for path in file_paths:
            try:
                doc = self.extract(path)
                documents.append(doc)
            except Exception as e:
                print(f"❌ Failed to extract {path}: {e}")
        
        print(f"✅ Extracted {len(documents)}/{len(file_paths)} documents")
        return documents


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      📄 JARVIS DOCUMENT EXTRACTORS DEMO 📄      ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create universal extractor
    extractor = DocumentExtractor()
    
    print("\n✅ Document extractors ready!")
    print("\n💡 Usage:")
    print("   extractor = DocumentExtractor()")
    print("   doc = extractor.extract('path/to/file.pdf')")
    print("   print(doc.content)")
    print("\n📚 Supported formats:")
    print("   - PDF (.pdf)")
    print("   - Word (.docx, .doc)")
    print("   - Text (.txt)")
    print("   - Markdown (.md, .markdown)")
    print("   - HTML (.html, .htm)")
