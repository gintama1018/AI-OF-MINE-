"""
⚙️ System Control Service
Manages Volume, Power, and Window operations
"""

import logging
import os
import ctypes
import subprocess
import time
from typing import Optional

logger = logging.getLogger(__name__)

class SystemControl:
    """
    Controls system-level functions
    """
    
    def __init__(self):
        pass
        
    # --- Application Management ---
    
    def open_application(self, app_name: str):
        """Open an application by name"""
        try:
            logger.info(f"📂 Opening application: {app_name}")
            # AppOpener's open() usually brings to front if already running
            # For now using simple start, in real app we'd use AppOpener library
            subprocess.Popen(f"start {app_name}", shell=True)
            return {'success': True, 'message': f"Opened {app_name}"}
        except Exception as e:
            logger.error(f"Failed to open {app_name}: {e}")
            return {'success': False, 'message': f"Could not open {app_name}"}

    def switch_to_application(self, app_name: str):
        """Switch focus to an application"""
        # For now, open() often handles switching too
        # In a real implementation, we would use pywinauto to focus specifically
        return self.open_application(app_name)

    def close_application(self, app_name: str):
        """Close an application (kill process)"""
        try:
            # This is aggressive, but effective for a basic assistant
            os.system(f"taskkill /f /im {app_name}.exe")
            logger.info(f"🛑 Closing: {app_name}")
            return {'success': True, 'message': f"Closing {app_name}"}
        except Exception as e:
            logger.error(f"Failed to close {app_name}: {e}")
            return {'success': False, 'message': f"Could not close {app_name}"}

    # --- Volume Control (using nircmd or SendKeys fallback) ---
    
    def set_volume(self, level: int):
        """
        Set volume (approximate, using media keys)
        Level is 0-100
        """
        logger.warning("Set volume to specific level requires pycaw. Using Up/Down.")
        pass

    def volume_up(self, amount: int = 5):
        """Increase volume"""
        for _ in range(amount):
            # VK_VOLUME_UP = 0xAF
            ctypes.windll.user32.keybd_event(0xAF, 0, 0, 0)
            ctypes.windll.user32.keybd_event(0xAF, 0, 2, 0)
        logger.info("🔊 Volume Up")

    def volume_down(self, amount: int = 5):
        """Decrease volume"""
        for _ in range(amount):
            # VK_VOLUME_DOWN = 0xAE
            ctypes.windll.user32.keybd_event(0xAE, 0, 0, 0)
            ctypes.windll.user32.keybd_event(0xAE, 0, 2, 0)
        logger.info("🔉 Volume Down")

    def mute(self):
        """Toggle Mute"""
        # VK_VOLUME_MUTE = 0xAD
        ctypes.windll.user32.keybd_event(0xAD, 0, 0, 0)
        ctypes.windll.user32.keybd_event(0xAD, 0, 2, 0)
        logger.info("🔇 Mute Toggled")

    # --- Power Management ---

    def lock_screen(self):
        """Lock the workstation"""
        ctypes.windll.user32.LockWorkStation()
        logger.info("🔒 Screen Locked")

    def sleep(self):
        """Put computer to sleep"""
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        logger.info("😴 Sleeping...")

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    sys_ctrl = SystemControl()
    
    print("Testing volume...")
    sys_ctrl.volume_up(5)
    time.sleep(1)
    sys_ctrl.volume_down(5)
