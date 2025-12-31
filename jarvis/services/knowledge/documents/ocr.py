"""
🖼️ JARVIS OCR Engine
Extract text from images in documents
"""

import os
from typing import Optional, List
from PIL import Image
import io


class OCREngine:
    """
    Optical Character Recognition for images
    
    Backends:
    - Tesseract OCR (pytesseract)
    - EasyOCR (GPU-accelerated)
    """
    
    def __init__(self, backend: str = "tesseract", language: str = "eng"):
        """
        Initialize OCR engine
        
        Args:
            backend: OCR backend (tesseract, easyocr)
            language: Language code (eng, spa, fra, etc.)
        """
        self.backend = backend
        self.language = language
        self.engine = None
        
        print(f"🖼️  Initializing OCR engine ({backend})...")
        
        if backend == "tesseract":
            self._init_tesseract()
        elif backend == "easyocr":
            self._init_easyocr()
        else:
            print(f"❌ Unknown backend: {backend}")
    
    def _init_tesseract(self):
        """Initialize Tesseract OCR"""
        try:
            import pytesseract
            self.pytesseract = pytesseract
            
            # Test if tesseract is installed
            try:
                version = pytesseract.get_tesseract_version()
                print(f"✅ Tesseract OCR ready (v{version})")
                self.engine = "tesseract"
            except Exception as e:
                print("⚠️  Tesseract not found. Please install:")
                print("   Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
                print("   Linux: sudo apt-get install tesseract-ocr")
                print("   Mac: brew install tesseract")
                self.engine = None
                
        except ImportError:
            print("⚠️  pytesseract not installed. Run: pip install pytesseract")
            self.engine = None
    
    def _init_easyocr(self):
        """Initialize EasyOCR"""
        try:
            import easyocr
            print("🔄 Loading EasyOCR models (this may take a moment)...")
            self.reader = easyocr.Reader([self.language])
            print("✅ EasyOCR ready (GPU-accelerated)")
            self.engine = "easyocr"
        except ImportError:
            print("⚠️  easyocr not installed. Run: pip install easyocr")
            self.engine = None
    
    def extract_from_image(self, image_path: str) -> str:
        """
        Extract text from image file
        
        Args:
            image_path: Path to image
        
        Returns:
            Extracted text
        """
        if not self.engine:
            raise RuntimeError("OCR engine not available")
        
        print(f"🖼️  Extracting text from: {image_path}")
        
        if self.engine == "tesseract":
            return self._extract_tesseract(image_path)
        elif self.engine == "easyocr":
            return self._extract_easyocr(image_path)
    
    def _extract_tesseract(self, image_path: str) -> str:
        """Extract using Tesseract"""
        image = Image.open(image_path)
        text = self.pytesseract.image_to_string(image, lang=self.language)
        print(f"✅ Extracted {len(text)} characters")
        return text
    
    def _extract_easyocr(self, image_path: str) -> str:
        """Extract using EasyOCR"""
        results = self.reader.readtext(image_path)
        text = "\n".join([result[1] for result in results])
        print(f"✅ Extracted {len(text)} characters")
        return text
    
    def extract_from_pdf(self, pdf_path: str) -> List[str]:
        """
        Extract text from PDF images (scanned PDFs)
        
        Args:
            pdf_path: Path to PDF
        
        Returns:
            List of text per page
        """
        if not self.engine:
            raise RuntimeError("OCR engine not available")
        
        print(f"📄 OCR processing PDF: {pdf_path}")
        
        try:
            from pdf2image import convert_from_path
        except ImportError:
            print("⚠️  pdf2image not installed. Run: pip install pdf2image")
            return []
        
        # Convert PDF pages to images
        print("🔄 Converting PDF to images...")
        images = convert_from_path(pdf_path)
        
        # Extract text from each page
        texts = []
        for i, image in enumerate(images, 1):
            print(f"   Page {i}/{len(images)}...")
            
            # Save to temp buffer
            buffer = io.BytesIO()
            image.save(buffer, format='PNG')
            buffer.seek(0)
            
            # Extract text
            if self.engine == "tesseract":
                text = self.pytesseract.image_to_string(image, lang=self.language)
            elif self.engine == "easyocr":
                # EasyOCR needs file path, save temp
                temp_path = f"temp_page_{i}.png"
                image.save(temp_path)
                results = self.reader.readtext(temp_path)
                text = "\n".join([result[1] for result in results])
                os.remove(temp_path)
            
            texts.append(text)
        
        print(f"✅ OCR completed for {len(texts)} pages")
        return texts


class SmartDocumentExtractor:
    """
    Smart document extractor with OCR fallback
    
    Try normal text extraction first, use OCR if needed
    """
    
    def __init__(self, text_extractor=None, ocr_engine=None):
        """
        Initialize smart extractor
        
        Args:
            text_extractor: Regular document extractor
            ocr_engine: OCR engine for images
        """
        self.text_extractor = text_extractor
        self.ocr_engine = ocr_engine
        
        print("🧠 Smart Document Extractor initialized")
    
    def extract(self, file_path: str, force_ocr: bool = False):
        """
        Extract text with OCR fallback
        
        Args:
            file_path: Path to file
            force_ocr: Force OCR even if text extraction works
        
        Returns:
            Extracted document
        """
        from pathlib import Path
        from services.knowledge.documents.extractors import ExtractedDocument
        
        ext = Path(file_path).suffix.lower()
        
        # Image files - use OCR directly
        if ext in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
            if not self.ocr_engine or not self.ocr_engine.engine:
                raise RuntimeError("OCR engine not available")
            
            text = self.ocr_engine.extract_from_image(file_path)
            return ExtractedDocument(
                content=text,
                metadata={'extraction_method': 'ocr'},
                file_path=file_path,
                file_type='image'
            )
        
        # PDF files - try text extraction first
        if ext == '.pdf' and not force_ocr:
            if self.text_extractor:
                try:
                    doc = self.text_extractor.extract(file_path)
                    
                    # Check if extraction was successful
                    if len(doc.content.strip()) > 100:
                        print("✅ Text extraction successful")
                        return doc
                    else:
                        print("⚠️  Little text found, trying OCR...")
                except Exception as e:
                    print(f"⚠️  Text extraction failed: {e}")
                    print("   Falling back to OCR...")
        
        # Use OCR for scanned PDFs
        if ext == '.pdf' and self.ocr_engine and self.ocr_engine.engine:
            texts = self.ocr_engine.extract_from_pdf(file_path)
            content = "\n\n".join([f"[Page {i+1}]\n{text}" for i, text in enumerate(texts)])
            
            return ExtractedDocument(
                content=content,
                metadata={'extraction_method': 'ocr', 'page_count': len(texts)},
                file_path=file_path,
                file_type='pdf'
            )
        
        # Regular extraction
        if self.text_extractor:
            return self.text_extractor.extract(file_path)
        
        raise RuntimeError("No extraction method available")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║          🖼️  JARVIS OCR ENGINE DEMO 🖼️          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create OCR engine
    ocr = OCREngine(backend="tesseract", language="eng")
    
    if ocr.engine:
        print("\n✅ OCR engine ready!")
        print("\n💡 Usage:")
        print("   # Extract from image")
        print("   text = ocr.extract_from_image('scan.png')")
        print("\n   # Extract from scanned PDF")
        print("   pages = ocr.extract_from_pdf('scanned.pdf')")
        print("\n   # Smart extraction (auto OCR fallback)")
        print("   smart = SmartDocumentExtractor(text_extractor, ocr)")
        print("   doc = smart.extract('document.pdf')")
    else:
        print("\n⚠️  OCR not available. Install dependencies:")
        print("   pip install pytesseract")
        print("   Download Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
