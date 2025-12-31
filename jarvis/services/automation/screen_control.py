"""
📸 JARVIS Screen Control Module
Screenshot, image detection, OCR
"""

import time
from typing import Optional, Tuple, List
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ImageMatch:
    """Image match result"""
    found: bool
    x: int = 0
    y: int = 0
    width: int = 0
    height: int = 0
    confidence: float = 0.0


class ScreenController:
    """
    Screen capture and recognition
    
    Features:
    - Screenshots (full/region)
    - Image detection on screen
    - OCR text extraction
    - Multi-monitor support
    """
    
    def __init__(self):
        """Initialize screen controller"""
        try:
            import pyautogui
            from PIL import Image
            
            self.pyautogui = pyautogui
            self.Image = Image
            self.available = True
            
            print("📸 Screen Controller initialized")
            
            # Try to load OCR
            self._init_ocr()
            
        except ImportError as e:
            print(f"⚠️  Missing dependencies: {e}")
            print("   Run: pip install pyautogui pillow")
            self.available = False
    
    def _init_ocr(self):
        """Initialize OCR engine"""
        try:
            import pytesseract
            self.pytesseract = pytesseract
            self.ocr_available = True
            print("✅ OCR engine loaded (Tesseract)")
        except ImportError:
            print("⚠️  pytesseract not installed. OCR disabled.")
            print("   Run: pip install pytesseract")
            print("   Install Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
            self.ocr_available = False
    
    # ========== SCREENSHOT ==========
    
    def screenshot(self, filepath: Optional[str] = None) -> Optional[any]:
        """
        Take screenshot
        
        Args:
            filepath: Path to save (None to return PIL Image)
        
        Returns:
            PIL Image or None
        """
        if not self.available:
            return None
        
        try:
            screenshot = self.pyautogui.screenshot()
            
            if filepath:
                screenshot.save(filepath)
                print(f"📸 Screenshot saved: {filepath}")
            else:
                print(f"📸 Screenshot captured")
            
            return screenshot
            
        except Exception as e:
            print(f"❌ Failed to capture screenshot: {e}")
            return None
    
    def screenshot_region(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        filepath: Optional[str] = None
    ) -> Optional[any]:
        """
        Take screenshot of specific region
        
        Args:
            x, y: Top-left corner
            width, height: Region size
            filepath: Path to save
        
        Returns:
            PIL Image or None
        """
        if not self.available:
            return None
        
        try:
            screenshot = self.pyautogui.screenshot(region=(x, y, width, height))
            
            if filepath:
                screenshot.save(filepath)
                print(f"📸 Region screenshot saved: {filepath}")
            else:
                print(f"📸 Region screenshot captured")
            
            return screenshot
            
        except Exception as e:
            print(f"❌ Failed to capture region: {e}")
            return None
    
    # ========== IMAGE DETECTION ==========
    
    def locate_image(
        self,
        image_path: str,
        confidence: float = 0.9,
        grayscale: bool = True
    ) -> ImageMatch:
        """
        Find image on screen
        
        Args:
            image_path: Path to image to find
            confidence: Match confidence (0.0-1.0)
            grayscale: Use grayscale for faster search
        
        Returns:
            ImageMatch result
        """
        if not self.available:
            return ImageMatch(found=False)
        
        print(f"🔍 Looking for image: {image_path}")
        
        try:
            location = self.pyautogui.locateOnScreen(
                image_path,
                confidence=confidence,
                grayscale=grayscale
            )
            
            if location:
                print(f"✅ Found image at ({location.left}, {location.top})")
                return ImageMatch(
                    found=True,
                    x=location.left,
                    y=location.top,
                    width=location.width,
                    height=location.height,
                    confidence=confidence
                )
            else:
                print(f"⚠️  Image not found")
                return ImageMatch(found=False)
                
        except Exception as e:
            print(f"❌ Failed to locate image: {e}")
            return ImageMatch(found=False)
    
    def locate_all_images(
        self,
        image_path: str,
        confidence: float = 0.9
    ) -> List[ImageMatch]:
        """
        Find all instances of image on screen
        
        Args:
            image_path: Path to image
            confidence: Match confidence
        
        Returns:
            List of matches
        """
        if not self.available:
            return []
        
        print(f"🔍 Looking for all instances of: {image_path}")
        
        try:
            locations = list(self.pyautogui.locateAllOnScreen(
                image_path,
                confidence=confidence
            ))
            
            matches = []
            for loc in locations:
                matches.append(ImageMatch(
                    found=True,
                    x=loc.left,
                    y=loc.top,
                    width=loc.width,
                    height=loc.height,
                    confidence=confidence
                ))
            
            print(f"✅ Found {len(matches)} instances")
            return matches
            
        except Exception as e:
            print(f"❌ Failed to locate images: {e}")
            return []
    
    def locate_image_center(self, image_path: str, confidence: float = 0.9) -> Optional[Tuple[int, int]]:
        """
        Get center position of image
        
        Args:
            image_path: Path to image
            confidence: Match confidence
        
        Returns:
            (x, y) center or None
        """
        if not self.available:
            return None
        
        try:
            center = self.pyautogui.locateCenterOnScreen(
                image_path,
                confidence=confidence
            )
            
            if center:
                print(f"✅ Image center at ({center.x}, {center.y})")
                return (center.x, center.y)
            else:
                print(f"⚠️  Image not found")
                return None
                
        except Exception as e:
            print(f"❌ Failed to locate center: {e}")
            return None
    
    def click_image(
        self,
        image_path: str,
        confidence: float = 0.9,
        clicks: int = 1,
        button: str = 'left'
    ) -> bool:
        """
        Find and click on image
        
        Args:
            image_path: Path to image
            confidence: Match confidence
            clicks: Number of clicks
            button: Mouse button
        
        Returns:
            Success status
        """
        center = self.locate_image_center(image_path, confidence)
        
        if center:
            try:
                self.pyautogui.click(center[0], center[1], clicks=clicks, button=button)
                print(f"🖱️  Clicked image at ({center[0]}, {center[1]})")
                return True
            except Exception as e:
                print(f"❌ Failed to click: {e}")
                return False
        
        return False
    
    # ========== OCR ==========
    
    def extract_text(self, image_path: Optional[str] = None) -> str:
        """
        Extract text from image or screenshot
        
        Args:
            image_path: Path to image (None for full screen)
        
        Returns:
            Extracted text
        """
        if not self.ocr_available:
            print("⚠️  OCR not available")
            return ""
        
        try:
            if image_path:
                image = self.Image.open(image_path)
                print(f"🔍 Extracting text from: {image_path}")
            else:
                image = self.pyautogui.screenshot()
                print(f"🔍 Extracting text from screen")
            
            text = self.pytesseract.image_to_string(image)
            
            print(f"✅ Extracted {len(text)} characters")
            return text
            
        except Exception as e:
            print(f"❌ Failed to extract text: {e}")
            return ""
    
    def extract_text_region(
        self,
        x: int,
        y: int,
        width: int,
        height: int
    ) -> str:
        """
        Extract text from screen region
        
        Args:
            x, y: Top-left corner
            width, height: Region size
        
        Returns:
            Extracted text
        """
        if not self.ocr_available:
            print("⚠️  OCR not available")
            return ""
        
        try:
            image = self.pyautogui.screenshot(region=(x, y, width, height))
            text = self.pytesseract.image_to_string(image)
            
            print(f"✅ Extracted {len(text)} characters from region")
            return text
            
        except Exception as e:
            print(f"❌ Failed to extract text: {e}")
            return ""
    
    def find_text_on_screen(self, search_text: str) -> bool:
        """
        Check if text appears on screen
        
        Args:
            search_text: Text to find
        
        Returns:
            True if found
        """
        screen_text = self.extract_text()
        found = search_text.lower() in screen_text.lower()
        
        if found:
            print(f"✅ Found text: '{search_text}'")
        else:
            print(f"⚠️  Text not found: '{search_text}'")
        
        return found
    
    # ========== UTILITY ==========
    
    def get_pixel_color(self, x: int, y: int) -> Tuple[int, int, int]:
        """
        Get color of pixel at position
        
        Args:
            x, y: Position
        
        Returns:
            (R, G, B) tuple
        """
        if not self.available:
            return (0, 0, 0)
        
        try:
            color = self.pyautogui.pixel(x, y)
            return color
        except Exception as e:
            print(f"❌ Failed to get pixel color: {e}")
            return (0, 0, 0)
    
    def wait_for_image(
        self,
        image_path: str,
        timeout: int = 30,
        confidence: float = 0.9
    ) -> bool:
        """
        Wait for image to appear on screen
        
        Args:
            image_path: Path to image
            timeout: Maximum wait time (seconds)
            confidence: Match confidence
        
        Returns:
            True if found
        """
        print(f"⏳ Waiting for image: {image_path} (timeout: {timeout}s)")
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            match = self.locate_image(image_path, confidence)
            if match.found:
                return True
            time.sleep(0.5)
        
        print(f"⏰ Timeout: Image not found")
        return False


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      📸 JARVIS SCREEN CONTROL DEMO 📸           ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    controller = ScreenController()
    
    if controller.available:
        print("\n✅ Screen Controller ready!")
        
        # Take screenshot
        print("\n📸 Taking screenshot...")
        screenshot = controller.screenshot()
        if screenshot:
            print(f"   Size: {screenshot.size}")
        
        # Get pixel color at mouse position
        import pyautogui
        x, y = pyautogui.position()
        color = controller.get_pixel_color(x, y)
        print(f"\n🎨 Pixel color at ({x}, {y}): RGB{color}")
        
        print("\n💡 Usage Examples:")
        print("  # Screenshots")
        print("  controller.screenshot('screen.png')")
        print("  controller.screenshot_region(0, 0, 500, 500, 'region.png')")
        print()
        print("  # Image detection")
        print("  match = controller.locate_image('button.png')")
        print("  controller.click_image('button.png')")
        print("  controller.wait_for_image('icon.png', timeout=10)")
        print()
        print("  # OCR")
        if controller.ocr_available:
            print("  text = controller.extract_text()")
            print("  text = controller.extract_text_region(0, 0, 500, 100)")
            print("  found = controller.find_text_on_screen('Hello')")
        else:
            print("  ⚠️  OCR not available - install Tesseract")
    else:
        print("\n⚠️  Install dependencies: pip install pyautogui pillow pytesseract")
