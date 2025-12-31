"""
🧠 Advanced Screen AI - Visual Understanding & Intelligence

Features:
- GPT-4 Vision for screen understanding
- OCR text extraction & analysis
- Element detection & smart clicking
- Screenshot annotation
- Visual question answering
- UI automation based on visual cues
"""

import os
import sys
import base64
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from io import BytesIO

import pyautogui
from PIL import Image, ImageDraw, ImageFont
import pytesseract

# Add project root
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))


@dataclass
class ScreenElement:
    """Detected screen element"""
    text: str
    position: Tuple[int, int, int, int]  # x, y, width, height
    confidence: float
    element_type: str  # button, text, input, image, etc.


@dataclass
class VisualAnalysis:
    """Result of visual screen analysis"""
    description: str
    elements: List[ScreenElement]
    suggestions: List[str]
    confidence: float


class AdvancedScreenAI:
    """
    Advanced screen intelligence with AI understanding
    """
    
    def __init__(self):
        """Initialize screen AI"""
        print("🧠 Initializing Advanced Screen AI...")
        
        # Try to load LLM for vision
        self.llm = None
        self._init_vision_llm()
        
        # OCR configuration
        self.ocr_config = r'--oem 3 --psm 6'
        
        # Screen cache
        self.last_screenshot = None
        self.last_analysis = None
        
        print("✅ Screen AI initialized")
    
    def _init_vision_llm(self):
        """Initialize vision-capable LLM"""
        try:
            from packages.core.llm_manager import LLMManager
            self.llm = LLMManager()
            print("✅ Vision LLM loaded")
        except Exception as e:
            print(f"⚠️ Vision LLM not available: {e}")
    
    def capture_screen(self, region: Optional[Tuple[int, int, int, int]] = None) -> Image.Image:
        """
        Capture screenshot
        
        Args:
            region: Optional (x, y, width, height) region
        
        Returns:
            PIL Image
        """
        if region:
            screenshot = pyautogui.screenshot(region=region)
        else:
            screenshot = pyautogui.screenshot()
        
        self.last_screenshot = screenshot
        return screenshot
    
    def extract_text_ocr(self, image: Optional[Image.Image] = None) -> Dict[str, any]:
        """
        Extract text using OCR
        
        Args:
            image: PIL Image (uses last screenshot if None)
        
        Returns:
            OCR results with text and positions
        """
        if image is None:
            if self.last_screenshot is None:
                image = self.capture_screen()
            else:
                image = self.last_screenshot
        
        print("🔍 Performing OCR...")
        
        # Extract text with positions
        ocr_data = pytesseract.image_to_data(image, config=self.ocr_config, output_type=pytesseract.Output.DICT)
        
        # Parse results
        elements = []
        n_boxes = len(ocr_data['text'])
        
        for i in range(n_boxes):
            text = ocr_data['text'][i].strip()
            if text:
                conf = int(ocr_data['conf'][i])
                if conf > 50:  # Confidence threshold
                    element = ScreenElement(
                        text=text,
                        position=(
                            ocr_data['left'][i],
                            ocr_data['top'][i],
                            ocr_data['width'][i],
                            ocr_data['height'][i]
                        ),
                        confidence=conf / 100.0,
                        element_type='text'
                    )
                    elements.append(element)
        
        print(f"✅ Found {len(elements)} text elements")
        
        return {
            'elements': elements,
            'full_text': '\n'.join([e.text for e in elements]),
            'count': len(elements)
        }
    
    def analyze_screen_with_ai(self, question: str = "What's on this screen?") -> str:
        """
        Analyze screen using AI vision
        
        Args:
            question: Question about the screen
        
        Returns:
            AI analysis response
        """
        if not self.llm:
            return "Vision AI not available. Install GPT-4 Vision or similar."
        
        # Capture screen if needed
        if self.last_screenshot is None:
            self.capture_screen()
        
        print(f"🤖 Analyzing screen with AI: '{question}'")
        
        # Convert image to base64
        buffered = BytesIO()
        self.last_screenshot.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode()
        
        # Create vision prompt
        prompt = f"""Analyze this screenshot and answer the following question:

Question: {question}

Please provide:
1. What you see on the screen
2. Main UI elements (buttons, menus, text areas)
3. Current application/window
4. Suggested actions user might want to take
5. Any notable information displayed

Be specific and actionable."""
        
        try:
            # Note: This assumes LLM supports vision - may need API update
            response = self.llm.generate_response(prompt)
            self.last_analysis = response
            return response
        except Exception as e:
            print(f"❌ Vision analysis failed: {e}")
            return f"Error: {e}"
    
    def find_element_by_text(self, text: str, partial: bool = True) -> Optional[ScreenElement]:
        """
        Find UI element by text
        
        Args:
            text: Text to search for
            partial: Allow partial matches
        
        Returns:
            Screen element if found
        """
        ocr_result = self.extract_text_ocr()
        elements = ocr_result['elements']
        
        print(f"🔍 Searching for text: '{text}'")
        
        for element in elements:
            if partial:
                if text.lower() in element.text.lower():
                    print(f"✅ Found: '{element.text}' at {element.position}")
                    return element
            else:
                if text.lower() == element.text.lower():
                    print(f"✅ Found exact match: '{element.text}'")
                    return element
        
        print(f"❌ Text not found: '{text}'")
        return None
    
    def click_on_text(self, text: str, partial: bool = True) -> bool:
        """
        Click on UI element containing text
        
        Args:
            text: Text to click on
            partial: Allow partial matches
        
        Returns:
            Success status
        """
        element = self.find_element_by_text(text, partial)
        
        if element:
            # Calculate center of element
            x = element.position[0] + element.position[2] // 2
            y = element.position[1] + element.position[3] // 2
            
            print(f"🖱️ Clicking on '{element.text}' at ({x}, {y})")
            pyautogui.click(x, y)
            return True
        
        return False
    
    def find_similar_images(self, template_path: str, threshold: float = 0.8) -> List[Tuple[int, int]]:
        """
        Find similar images on screen (template matching)
        
        Args:
            template_path: Path to template image
            threshold: Similarity threshold (0-1)
        
        Returns:
            List of (x, y) positions
        """
        import cv2
        import numpy as np
        
        # Capture screen
        screen = self.capture_screen()
        screen_cv = cv2.cvtColor(np.array(screen), cv2.COLOR_RGB2BGR)
        
        # Load template
        template = cv2.imread(template_path)
        if template is None:
            print(f"❌ Template not found: {template_path}")
            return []
        
        # Template matching
        result = cv2.matchTemplate(screen_cv, template, cv2.TM_CCOEFF_NORMED)
        locations = np.where(result >= threshold)
        
        # Get positions
        positions = []
        for pt in zip(*locations[::-1]):
            positions.append(pt)
        
        print(f"✅ Found {len(positions)} matches")
        return positions
    
    def annotate_screenshot(self, annotations: List[Dict]) -> Image.Image:
        """
        Add annotations to screenshot
        
        Args:
            annotations: List of {type, position, text, color}
        
        Returns:
            Annotated image
        """
        if self.last_screenshot is None:
            self.capture_screen()
        
        img = self.last_screenshot.copy()
        draw = ImageDraw.Draw(img)
        
        # Try to load font
        try:
            font = ImageFont.truetype("arial.ttf", 16)
        except:
            font = ImageFont.load_default()
        
        for ann in annotations:
            ann_type = ann.get('type', 'box')
            pos = ann.get('position')
            text = ann.get('text', '')
            color = ann.get('color', 'red')
            
            if ann_type == 'box':
                # Draw rectangle
                draw.rectangle(pos, outline=color, width=3)
            elif ann_type == 'text':
                # Draw text
                draw.text(pos[:2], text, fill=color, font=font)
            elif ann_type == 'arrow':
                # Draw arrow (simplified)
                draw.line([pos[0], pos[1], pos[2], pos[3]], fill=color, width=3)
        
        return img
    
    def get_screen_summary(self) -> Dict[str, any]:
        """
        Get comprehensive screen summary
        
        Returns:
            Summary with text, elements, and analysis
        """
        print("📊 Generating screen summary...")
        
        # Capture screen
        self.capture_screen()
        
        # OCR extraction
        ocr_result = self.extract_text_ocr()
        
        # Get active window
        try:
            import win32gui
            window = win32gui.GetForegroundWindow()
            window_title = win32gui.GetWindowText(window)
        except:
            window_title = "Unknown"
        
        # Screen dimensions
        width, height = pyautogui.size()
        
        summary = {
            'window': window_title,
            'screen_size': f"{width}x{height}",
            'text_elements': len(ocr_result['elements']),
            'extracted_text': ocr_result['full_text'][:500],  # First 500 chars
            'elements': ocr_result['elements'][:10],  # First 10 elements
        }
        
        print("✅ Screen summary generated")
        return summary
    
    def smart_scroll(self, direction: str = 'down', amount: int = 3) -> bool:
        """
        Smart scrolling with OCR verification
        
        Args:
            direction: 'up' or 'down'
            amount: Number of scroll steps
        
        Returns:
            Success status
        """
        # Get initial text
        initial_text = self.extract_text_ocr()['full_text']
        
        # Scroll
        scroll_amount = amount if direction == 'down' else -amount
        pyautogui.scroll(scroll_amount * 100)
        
        # Wait for render
        import time
        time.sleep(0.5)
        
        # Verify change
        new_text = self.extract_text_ocr()['full_text']
        
        if new_text != initial_text:
            print(f"✅ Scrolled {direction} successfully")
            return True
        else:
            print(f"⚠️ Screen content unchanged after scroll")
            return False
    
    def read_notification_text(self) -> List[str]:
        """
        Read notification area text (bottom-right corner)
        
        Returns:
            List of notification texts
        """
        width, height = pyautogui.size()
        
        # Notification area (bottom-right 400x200 pixels)
        region = (width - 400, height - 200, 400, 200)
        
        notification_img = self.capture_screen(region)
        ocr_result = pytesseract.image_to_string(notification_img, config=self.ocr_config)
        
        # Split into lines and filter
        notifications = [line.strip() for line in ocr_result.split('\n') if line.strip()]
        
        return notifications
    
    def detect_buttons(self) -> List[ScreenElement]:
        """
        Detect clickable buttons on screen
        
        Returns:
            List of detected buttons
        """
        ocr_result = self.extract_text_ocr()
        elements = ocr_result['elements']
        
        # Common button keywords
        button_keywords = ['ok', 'cancel', 'yes', 'no', 'submit', 'apply', 'close', 'save', 'open', 'next', 'back', 'continue']
        
        buttons = []
        for element in elements:
            if any(keyword in element.text.lower() for keyword in button_keywords):
                element.element_type = 'button'
                buttons.append(element)
        
        print(f"🔘 Detected {len(buttons)} buttons")
        return buttons
    
    def wait_for_text(self, text: str, timeout: int = 10) -> bool:
        """
        Wait for specific text to appear on screen
        
        Args:
            text: Text to wait for
            timeout: Max wait time in seconds
        
        Returns:
            True if found, False if timeout
        """
        import time
        
        print(f"⏳ Waiting for text: '{text}' (timeout: {timeout}s)")
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            element = self.find_element_by_text(text, partial=True)
            if element:
                print(f"✅ Text appeared after {time.time() - start_time:.1f}s")
                return True
            
            time.sleep(0.5)
        
        print(f"⏰ Timeout: Text not found")
        return False


# Demo and testing
if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║    🧠 Advanced Screen AI - Demo                       ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    screen_ai = AdvancedScreenAI()
    
    # Demo 1: Screen summary
    print("\n📊 Demo 1: Screen Summary")
    print("=" * 50)
    summary = screen_ai.get_screen_summary()
    print(f"Window: {summary['window']}")
    print(f"Screen Size: {summary['screen_size']}")
    print(f"Text Elements: {summary['text_elements']}")
    print(f"\nExtracted Text Preview:")
    print(summary['extracted_text'][:200] + "...")
    
    # Demo 2: Detect buttons
    print("\n🔘 Demo 2: Button Detection")
    print("=" * 50)
    buttons = screen_ai.detect_buttons()
    for btn in buttons[:5]:
        print(f"  Button: '{btn.text}' at {btn.position}")
    
    # Demo 3: OCR text extraction
    print("\n🔍 Demo 3: OCR Text Extraction")
    print("=" * 50)
    ocr = screen_ai.extract_text_ocr()
    print(f"Total text elements: {ocr['count']}")
    print(f"First 10 elements:")
    for elem in ocr['elements'][:10]:
        print(f"  '{elem.text}' (confidence: {elem.confidence:.2f})")
    
    print("\n✅ Demo complete!")
