"""
⌨️ JARVIS Input Control Module
Mouse and keyboard automation
"""

import time
from typing import Tuple, List, Optional
from dataclasses import dataclass


@dataclass
class Position:
    """Screen position"""
    x: int
    y: int


class InputController:
    """
    Control mouse and keyboard
    
    Features:
    - Mouse movement and clicks
    - Keyboard typing and shortcuts
    - Scroll operations
    - Drag and drop
    - Realistic timing
    """
    
    def __init__(self, typing_speed: float = 0.05):
        """
        Initialize input controller
        
        Args:
            typing_speed: Delay between keystrokes (seconds)
        """
        try:
            import pyautogui
            
            self.pyautogui = pyautogui
            self.typing_speed = typing_speed
            self.available = True
            
            # Safety features
            pyautogui.FAILSAFE = True  # Move mouse to corner to stop
            pyautogui.PAUSE = 0.1  # Pause between actions
            
            print("⌨️  Input Controller initialized")
            print(f"   Typing speed: {typing_speed}s per key")
            print(f"   Failsafe: Enabled (move to corner to stop)")
            
        except ImportError:
            print("⚠️  PyAutoGUI not installed. Run: pip install pyautogui")
            self.available = False
    
    # ========== MOUSE CONTROL ==========
    
    def get_mouse_position(self) -> Position:
        """Get current mouse position"""
        if not self.available:
            return Position(0, 0)
        
        x, y = self.pyautogui.position()
        return Position(x, y)
    
    def move_mouse(self, x: int, y: int, duration: float = 0.5) -> bool:
        """
        Move mouse to position
        
        Args:
            x: X coordinate
            y: Y coordinate
            duration: Movement duration (seconds)
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            self.pyautogui.moveTo(x, y, duration=duration)
            print(f"🖱️  Moved mouse to ({x}, {y})")
            return True
        except Exception as e:
            print(f"❌ Failed to move mouse: {e}")
            return False
    
    def move_mouse_relative(self, dx: int, dy: int, duration: float = 0.5) -> bool:
        """Move mouse relative to current position"""
        if not self.available:
            return False
        
        try:
            self.pyautogui.moveRel(dx, dy, duration=duration)
            print(f"🖱️  Moved mouse by ({dx}, {dy})")
            return True
        except Exception as e:
            print(f"❌ Failed to move mouse: {e}")
            return False
    
    def click(
        self,
        x: Optional[int] = None,
        y: Optional[int] = None,
        button: str = 'left',
        clicks: int = 1
    ) -> bool:
        """
        Click mouse
        
        Args:
            x: X coordinate (None for current position)
            y: Y coordinate (None for current position)
            button: 'left', 'right', or 'middle'
            clicks: Number of clicks (1=single, 2=double)
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            if x is not None and y is not None:
                self.pyautogui.click(x, y, clicks=clicks, button=button)
                print(f"🖱️  Clicked {button} at ({x}, {y}) x{clicks}")
            else:
                self.pyautogui.click(clicks=clicks, button=button)
                print(f"🖱️  Clicked {button} at current position x{clicks}")
            
            return True
        except Exception as e:
            print(f"❌ Failed to click: {e}")
            return False
    
    def double_click(self, x: Optional[int] = None, y: Optional[int] = None) -> bool:
        """Double-click"""
        return self.click(x, y, clicks=2)
    
    def right_click(self, x: Optional[int] = None, y: Optional[int] = None) -> bool:
        """Right-click"""
        return self.click(x, y, button='right')
    
    def drag(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        duration: float = 1.0,
        button: str = 'left'
    ) -> bool:
        """
        Drag from one position to another
        
        Args:
            x1, y1: Start position
            x2, y2: End position
            duration: Drag duration
            button: Mouse button
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            # Move to start
            self.pyautogui.moveTo(x1, y1, duration=0.2)
            # Drag to end
            self.pyautogui.dragTo(x2, y2, duration=duration, button=button)
            print(f"🖱️  Dragged from ({x1}, {y1}) to ({x2}, {y2})")
            return True
        except Exception as e:
            print(f"❌ Failed to drag: {e}")
            return False
    
    def scroll(self, amount: int, x: Optional[int] = None, y: Optional[int] = None) -> bool:
        """
        Scroll mouse wheel
        
        Args:
            amount: Scroll amount (positive=up, negative=down)
            x, y: Position to scroll at (None for current)
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            if x is not None and y is not None:
                self.pyautogui.scroll(amount, x, y)
            else:
                self.pyautogui.scroll(amount)
            
            direction = "up" if amount > 0 else "down"
            print(f"🖱️  Scrolled {direction} by {abs(amount)}")
            return True
        except Exception as e:
            print(f"❌ Failed to scroll: {e}")
            return False
    
    # ========== KEYBOARD CONTROL ==========
    
    def type_text(self, text: str, interval: Optional[float] = None) -> bool:
        """
        Type text with realistic timing
        
        Args:
            text: Text to type
            interval: Delay between keys (uses typing_speed if None)
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        interval = interval or self.typing_speed
        
        try:
            self.pyautogui.typewrite(text, interval=interval)
            print(f"⌨️  Typed: {text[:50]}{'...' if len(text) > 50 else ''}")
            return True
        except Exception as e:
            print(f"❌ Failed to type: {e}")
            return False
    
    def press_key(self, key: str, presses: int = 1) -> bool:
        """
        Press a key
        
        Args:
            key: Key name (e.g., 'enter', 'space', 'esc', 'a')
            presses: Number of times to press
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            self.pyautogui.press(key, presses=presses)
            print(f"⌨️  Pressed: {key} x{presses}")
            return True
        except Exception as e:
            print(f"❌ Failed to press key: {e}")
            return False
    
    def hotkey(self, *keys: str) -> bool:
        """
        Press key combination (e.g., 'ctrl', 'c' for Ctrl+C)
        
        Args:
            *keys: Keys to press together
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            self.pyautogui.hotkey(*keys)
            print(f"⌨️  Hotkey: {'+'.join(keys)}")
            return True
        except Exception as e:
            print(f"❌ Failed to press hotkey: {e}")
            return False
    
    def write(self, text: str) -> bool:
        """
        Write text instantly (no delay, supports special characters)
        
        Args:
            text: Text to write
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        try:
            self.pyautogui.write(text)
            print(f"⌨️  Wrote: {text[:50]}{'...' if len(text) > 50 else ''}")
            return True
        except Exception as e:
            print(f"❌ Failed to write: {e}")
            return False
    
    # ========== COMMON SHORTCUTS ==========
    
    def copy(self) -> bool:
        """Ctrl+C"""
        return self.hotkey('ctrl', 'c')
    
    def paste(self) -> bool:
        """Ctrl+V"""
        return self.hotkey('ctrl', 'v')
    
    def cut(self) -> bool:
        """Ctrl+X"""
        return self.hotkey('ctrl', 'x')
    
    def select_all(self) -> bool:
        """Ctrl+A"""
        return self.hotkey('ctrl', 'a')
    
    def undo(self) -> bool:
        """Ctrl+Z"""
        return self.hotkey('ctrl', 'z')
    
    def redo(self) -> bool:
        """Ctrl+Y"""
        return self.hotkey('ctrl', 'y')
    
    def save(self) -> bool:
        """Ctrl+S"""
        return self.hotkey('ctrl', 's')
    
    def find(self) -> bool:
        """Ctrl+F"""
        return self.hotkey('ctrl', 'f')
    
    def new_tab(self) -> bool:
        """Ctrl+T"""
        return self.hotkey('ctrl', 't')
    
    def close_tab(self) -> bool:
        """Ctrl+W"""
        return self.hotkey('ctrl', 'w')
    
    def refresh(self) -> bool:
        """F5"""
        return self.press_key('f5')
    
    def alt_tab(self) -> bool:
        """Alt+Tab (switch windows)"""
        return self.hotkey('alt', 'tab')
    
    def win_key(self) -> bool:
        """Windows key (open start menu)"""
        return self.press_key('win')
    
    # ========== UTILITY METHODS ==========
    
    def wait(self, seconds: float):
        """Wait for specified seconds"""
        time.sleep(seconds)
        print(f"⏳ Waited {seconds}s")
    
    def get_screen_size(self) -> Tuple[int, int]:
        """Get screen dimensions"""
        if not self.available:
            return (0, 0)
        
        return self.pyautogui.size()


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      ⌨️  JARVIS INPUT CONTROL DEMO ⌨️           ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    controller = InputController()
    
    if controller.available:
        print("\n✅ Input Controller ready!")
        
        # Get info
        pos = controller.get_mouse_position()
        print(f"\n🖱️  Mouse Position: ({pos.x}, {pos.y})")
        
        screen_w, screen_h = controller.get_screen_size()
        print(f"🖥️  Screen Size: {screen_w}x{screen_h}")
        
        print("\n💡 Usage Examples:")
        print("  # Mouse")
        print("  controller.move_mouse(100, 100)")
        print("  controller.click(200, 200)")
        print("  controller.double_click()")
        print("  controller.right_click()")
        print("  controller.drag(0, 0, 100, 100)")
        print("  controller.scroll(10)  # Scroll up")
        print()
        print("  # Keyboard")
        print("  controller.type_text('Hello, JARVIS!')")
        print("  controller.press_key('enter')")
        print("  controller.hotkey('ctrl', 'c')  # Copy")
        print("  controller.copy()  # Same as above")
        print()
        print("  # Common shortcuts")
        print("  controller.save()  # Ctrl+S")
        print("  controller.new_tab()  # Ctrl+T")
        print("  controller.alt_tab()  # Switch windows")
        
        print("\n⚠️  SAFETY: Move mouse to top-left corner to emergency stop!")
    else:
        print("\n⚠️  Install dependencies: pip install pyautogui")
