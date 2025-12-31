"""
⌨️ App Writer Service
Automatically type code/text into Notepad, VS Code, or any active window.
"""

import logging
import pyautogui
import time
import subprocess
from pathlib import Path
from typing import Optional
import pyperclip

logger = logging.getLogger(__name__)


class AppWriter:
    """Auto-type into applications."""
    
    def __init__(self):
        """Initialize app writer."""
        logger.info("⌨️ Initializing App Writer...")
        
        # Safety settings
        pyautogui.PAUSE = 0.05  # Small pause between actions
        pyautogui.FAILSAFE = True  # Move mouse to corner to abort
        
        logger.info("✅ App Writer initialized")
    
    def open_notepad(self) -> bool:
        """Open Notepad."""
        try:
            logger.info("📝 Opening Notepad...")
            subprocess.Popen(['notepad.exe'])
            time.sleep(1)  # Wait for notepad to open
            logger.info("✅ Notepad opened")
            return True
        except Exception as e:
            logger.error(f"Failed to open Notepad: {e}")
            return False
    
    def open_vscode(self, folder: Optional[str] = None) -> bool:
        """Open VS Code."""
        try:
            logger.info("💻 Opening VS Code...")
            cmd = ['code']
            if folder:
                cmd.append(folder)
            subprocess.Popen(cmd)
            time.sleep(2)  # Wait for VS Code to open
            logger.info("✅ VS Code opened")
            return True
        except Exception as e:
            logger.error(f"Failed to open VS Code: {e}")
            return False
    
    def type_text_slow(self, text: str, delay: float = 0.02) -> bool:
        """
        Type text character by character - like ChatGPT/Claude!
        Professional AI typing animation.
        
        Args:
            text: Text to type
            delay: Delay between characters (0.02 = smooth and fast)
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"⌨️ AI-style typing {len(text)} characters...")
            
            # Type each character with smooth animation
            for char in text:
                pyautogui.press(char) if char in ['\n', '\t'] else pyautogui.write(char, interval=0)
                time.sleep(delay)  # Small delay for typing effect
            
            logger.info("✅ Text typed successfully (AI style)")
            return True
            
        except Exception as e:
            logger.error(f"Typing failed: {e}")
            return False
    
    def type_text_fast(self, text: str) -> bool:
        """
        Type text using clipboard (instant).
        
        Args:
            text: Text to type
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"⌨️ Typing {len(text)} characters (fast)...")
            
            # Copy to clipboard
            pyperclip.copy(text)
            time.sleep(0.1)
            
            # Paste
            pyautogui.hotkey('ctrl', 'v')
            
            logger.info("✅ Text pasted successfully")
            return True
            
        except Exception as e:
            logger.error(f"Pasting failed: {e}")
            return False
    
    def save_file(self, filename: str = "untitled.txt") -> bool:
        """
        Save current file (Ctrl+S and enter filename).
        
        Args:
            filename: Name to save as
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"💾 Saving file as: {filename}")
            
            # Press Ctrl+S
            pyautogui.hotkey('ctrl', 's')
            time.sleep(0.5)
            
            # Type filename
            pyautogui.write(filename, interval=0.05)
            time.sleep(0.2)
            
            # Press Enter
            pyautogui.press('enter')
            
            logger.info("✅ File saved")
            return True
            
        except Exception as e:
            logger.error(f"Save failed: {e}")
            return False
    
    def run_python_file(self) -> bool:
        """Run Python file (F5 in VS Code or save and run in terminal)."""
        try:
            logger.info("▶️ Running Python file...")
            
            # Try F5 (VS Code run)
            pyautogui.press('f5')
            
            logger.info("✅ Execution triggered")
            return True
            
        except Exception as e:
            logger.error(f"Run failed: {e}")
            return False
    
    def new_file(self) -> bool:
        """Create new file (Ctrl+N)."""
        try:
            logger.info("📄 Creating new file...")
            pyautogui.hotkey('ctrl', 'n')
            time.sleep(0.5)
            logger.info("✅ New file created")
            return True
        except Exception as e:
            logger.error(f"New file failed: {e}")
            return False
    
    def select_all(self) -> bool:
        """Select all text (Ctrl+A)."""
        try:
            pyautogui.hotkey('ctrl', 'a')
            return True
        except Exception as e:
            logger.error(f"Select all failed: {e}")
            return False
    
    def delete_text(self) -> bool:
        """Delete selected text."""
        try:
            pyautogui.press('delete')
            return True
        except Exception as e:
            logger.error(f"Delete failed: {e}")
            return False


# Singleton
_app_writer = None

def get_app_writer():
    """Get singleton instance."""
    global _app_writer
    if _app_writer is None:
        _app_writer = AppWriter()
    return _app_writer
