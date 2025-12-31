"""
⌨️ Keyboard & Mouse Automation Service
Safe wrapper around pyautogui for physical input simulation
"""

import logging
import time
import pyautogui
import pyperclip
from typing import Optional, Tuple, List

logger = logging.getLogger(__name__)

class InputController:
    """
    Controls keyboard and mouse with safety features
    """
    
    def __init__(self):
        # FAILSAFE: Drag mouse to top-left corner to abort
        pyautogui.FAILSAFE = True
        
        # Default pause between actions
        pyautogui.PAUSE = 0.1
        
    def type_text(self, text: str, interval: float = 0.01):
        """Type text (handles special characters via clipboard for speed)"""
        try:
            # For long text or special chars, clipboard is safer/faster
            if len(text) > 10 or any(c in text for c in "!@#$%^&*()_+{}|:\"<>?"):
                pyperclip.copy(text)
                time.sleep(0.1)
                pyautogui.hotkey('ctrl', 'v')
            else:
                pyautogui.write(text, interval=interval)
            logger.info(f"⌨️ Typed: {text[:20]}...")
        except Exception as e:
            logger.error(f"Error typing: {e}")

    def press_key(self, key: str):
        """Press a single key"""
        try:
            pyautogui.press(key)
        except Exception as e:
            logger.error(f"Error pressing key {key}: {e}")

    def press_hotkey(self, keys: List[str]):
        """Press a combination of keys (e.g., ['ctrl', 'c'])"""
        try:
            pyautogui.hotkey(*keys)
            logger.info(f"⌨️ Hotkey: {'+'.join(keys)}")
        except Exception as e:
            logger.error(f"Error pressing hotkey: {e}")

    def click(self, x: Optional[int] = None, y: Optional[int] = None, clicks: int = 1, button: str = 'left'):
        """Click mouse at current or specific location"""
        try:
            if x is not None and y is not None:
                pyautogui.click(x, y, clicks=clicks, button=button)
            else:
                pyautogui.click(clicks=clicks, button=button)
            logger.info(f"🖱️ Clicked {button} ({clicks}x)")
        except Exception as e:
            logger.error(f"Error clicking: {e}")

    def scroll(self, amount: int):
        """Scroll up (positive) or down (negative)"""
        try:
            pyautogui.scroll(amount)
            logger.info(f"🖱️ Scrolled {amount}")
        except Exception as e:
            logger.error(f"Error scrolling: {e}")

    def move_to(self, x: int, y: int, duration: float = 0.2):
        """Move mouse to coordinates"""
        try:
            pyautogui.moveTo(x, y, duration=duration)
        except Exception as e:
            logger.error(f"Error moving mouse: {e}")

    def drag_rel(self, x_offset: int, y_offset: int, duration: float = 0.2):
        """Drag mouse relative to current position"""
        try:
            pyautogui.dragRel(x_offset, y_offset, duration=duration)
        except Exception as e:
            logger.error(f"Error dragging mouse: {e}")

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    input_ctrl = InputController()
    
    print("Testing in 3 seconds... Switch to a text editor!")
    time.sleep(3)
    
    input_ctrl.type_text("Hello from JARVIS!")
    input_ctrl.press_key("enter")
    input_ctrl.type_text("This is a test of the input system.")
