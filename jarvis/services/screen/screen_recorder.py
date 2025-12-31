"""
🎥 Screen Recording Service
Record screen, annotate screenshots using pyautogui and OpenCV.
"""

import logging
import pyautogui
from pathlib import Path
from datetime import datetime
from typing import Optional
import subprocess

logger = logging.getLogger(__name__)


class ScreenRecorder:
    """Screen recording and annotation."""
    
    def __init__(self):
        """Initialize screen recorder."""
        logger.info("🎥 Initializing Screen Recorder...")
        
        self.output_folder = Path.home() / "Videos" / "JARVIS Recordings"
        self.output_folder.mkdir(parents=True, exist_ok=True)
        
        self.is_recording = False
        self.current_process = None
        
        logger.info("✅ Screen Recorder initialized")
    
    def start_recording(self, filename: Optional[str] = None) -> bool:
        """
        Start screen recording using Windows Game Bar.
        
        Args:
            filename: Output filename (optional)
            
        Returns:
            True if started
        """
        try:
            logger.info("🎥 Starting screen recording...")
            
            if not filename:
                filename = f"recording_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            
            # Use Windows Game Bar (Win+G then Win+Alt+R)
            # Or use FFmpeg if installed
            logger.info("Press Win+G then Win+Alt+R to start recording")
            logger.info("Or use: ffmpeg if installed")
            
            # Simulate Win+Alt+R (Game Bar shortcut)
            pyautogui.hotkey('win', 'alt', 'r')
            
            self.is_recording = True
            logger.info("✅ Recording started (use Game Bar)")
            return True
            
        except Exception as e:
            logger.error(f"Failed to start recording: {e}")
            return False
    
    def stop_recording(self) -> bool:
        """Stop screen recording."""
        try:
            logger.info("⏹️ Stopping recording...")
            
            # Stop Game Bar recording
            pyautogui.hotkey('win', 'alt', 'r')
            
            self.is_recording = False
            logger.info("✅ Recording stopped")
            return True
            
        except Exception as e:
            logger.error(f"Failed to stop recording: {e}")
            return False
    
    def annotate_screenshot(self, text: str, position: tuple = (50, 50)) -> Optional[str]:
        """
        Take screenshot and add text annotation.
        
        Args:
            text: Text to add to screenshot
            position: (x, y) position for text
            
        Returns:
            Path to annotated screenshot
        """
        try:
            logger.info(f"📸 Taking annotated screenshot...")
            
            # Take screenshot
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = self.output_folder / f"screenshot_{timestamp}.png"
            
            screenshot = pyautogui.screenshot()
            
            # Add text annotation (requires PIL)
            try:
                from PIL import Image, ImageDraw, ImageFont
                
                draw = ImageDraw.Draw(screenshot)
                try:
                    font = ImageFont.truetype("arial.ttf", 40)
                except:
                    font = ImageFont.load_default()
                
                draw.text(position, text, fill=(255, 0, 0), font=font)
                
            except ImportError:
                logger.warning("PIL not installed, saving without annotation")
            
            screenshot.save(str(output_path))
            
            logger.info(f"✅ Annotated screenshot saved: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Failed to create annotated screenshot: {e}")
            return None


# Singleton
_screen_recorder = None

def get_screen_recorder():
    """Get singleton instance."""
    global _screen_recorder
    if _screen_recorder is None:
        _screen_recorder = ScreenRecorder()
    return _screen_recorder
