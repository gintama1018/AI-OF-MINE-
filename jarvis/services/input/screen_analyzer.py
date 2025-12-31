"""
👁️ Screen Analyzer Service
Visual understanding of the screen using OpenCV and PyAutoGUI
"""

import logging
import pyautogui
import cv2
import numpy as np
from typing import Optional, Tuple, Dict

logger = logging.getLogger(__name__)

class ScreenAnalyzer:
    """
    Analyzes screen content to find elements
    """
    
    def __init__(self):
        pass
        
    def take_screenshot(self, region: Optional[Tuple[int, int, int, int]] = None) -> np.ndarray:
        """
        Take screenshot and return as OpenCV image
        
        Args:
            region: (left, top, width, height) or None for full screen
            
        Returns:
            OpenCV image (BGR numpy array)
        """
        try:
            # Capture
            screenshot = pyautogui.screenshot(region=region)
            
            # Convert to numpy array (RGB)
            img_np = np.array(screenshot)
            
            # Convert RGB to BGR (for OpenCV)
            img_bgr = cv2.cvtColor(img_np, cv2.COLOR_RGB2BGR)
            
            return img_bgr
        except Exception as e:
            logger.error(f"Screenshot failed: {e}")
            return None

    def find_image(self, template_path: str, confidence: float = 0.8) -> Optional[Tuple[int, int]]:
        """
        Find an image template on screen
        
        Args:
            template_path: Path to image file to find
            confidence: Match confidence (0.0 - 1.0)
            
        Returns:
            (x, y) center coordinates or None
        """
        try:
            location = pyautogui.locateCenterOnScreen(template_path, confidence=confidence)
            if location:
                return (location.x, location.y)
            return None
        except Exception as e:
            logger.debug(f"Image not found ({template_path}): {e}")
            return None

    def get_screen_size(self) -> Tuple[int, int]:
        """Get screen width and height"""
        return pyautogui.size()

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    analyzer = ScreenAnalyzer()
    
    print(f"Screen size: {analyzer.get_screen_size()}")
    
    img = analyzer.take_screenshot()
    if img is not None:
        print(f"Screenshot taken: {img.shape}")
