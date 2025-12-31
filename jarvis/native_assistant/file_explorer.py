"""
📁 File Explorer Control - Deep Navigation
Professional File Explorer automation
"""

import logging
import os
import subprocess
import time
import pyautogui
from typing import Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class FileExplorerControl:
    """Deep File Explorer control and navigation"""
    
    def __init__(self):
        logger.info("📁 Initializing File Explorer Control...")
        
        # Shell command / path mapping (resolved to actual filesystem paths where possible)
        home = Path.home()
        self.shell_locations = {
            'downloads': str(home / 'Downloads'),
            'documents': str(home / 'Documents'),
            'desktop': str(home / 'Desktop'),
            'pictures': str(home / 'Pictures'),
            'videos': str(home / 'Videos'),
            'music': str(home / 'Music'),
            'this pc': 'This PC',
            'recent': 'shell:Recent',
            'quick access': 'shell:Quick',
        }
        
        logger.info("✅ File Explorer Control ready")
    
    def open_location(self, location: str, use_existing: bool = False) -> dict:
        """
        Open location in Explorer
        
        Args:
            location: Location name or path
            use_existing: If True, navigate within existing window
        """
        try:
            location_lower = location.lower()
            
            # Get shell command or use direct path
            path = self.shell_locations.get(location_lower, location)

            # If path points to a folder name like 'This PC' or a shell token, fall back to given location
            # But for typical folders we've resolved real paths above
            
            if use_existing:
                # Navigate within existing Explorer
                logger.info(f"📂 Navigating to {location} in active window...")
                # Focus address bar and type resolved path (if it's a filesystem path)
                pyautogui.hotkey('alt', 'd')  # Focus address bar
                time.sleep(0.2)
                # If this looks like a filesystem path, write it; otherwise try typing the label
                if os.path.exists(path):
                    pyautogui.write(path, interval=0.03)
                else:
                    pyautogui.write(location, interval=0.03)
                pyautogui.press('enter')
            else:
                # Open new Explorer window
                logger.info(f"📂 Opening {location} in new window...")
                subprocess.run(['explorer.exe', path], shell=True)
            
            return {'success': True, 'message': f'Opened {location}, sir.'}
        
        except Exception as e:
            logger.error(f"Failed to open location: {e}")
            return {'success': False, 'message': f'Could not open {location}.'}
    
    def navigate_to_path(self, path: str) -> dict:
        """Navigate to specific path in active Explorer"""
        try:
            logger.info(f"🧭 Navigating to {path}...")
            pyautogui.hotkey('alt', 'd')
            time.sleep(0.2)
            pyautogui.write(path, interval=0.03)
            pyautogui.press('enter')
            return {'success': True, 'message': f'Navigated to {path}, sir.'}
        except Exception as e:
            logger.error(f"Failed to navigate: {e}")
            return {'success': False, 'message': 'Could not navigate.'}
    
    def go_back(self) -> dict:
        """Navigate back (Alt+Left)"""
        try:
            pyautogui.hotkey('alt', 'left')
            return {'success': True, 'message': 'Going back, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not go back.'}
    
    def go_forward(self) -> dict:
        """Navigate forward (Alt+Right)"""
        try:
            pyautogui.hotkey('alt', 'right')
            return {'success': True, 'message': 'Going forward, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not go forward.'}
    
    def go_up(self) -> dict:
        """Go up one folder (Alt+Up)"""
        try:
            pyautogui.hotkey('alt', 'up')
            return {'success': True, 'message': 'Going up one folder, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not go up.'}
    
    def new_folder(self, name: str = None) -> dict:
        """Create new folder (Ctrl+Shift+N)"""
        try:
            pyautogui.hotkey('ctrl', 'shift', 'n')
            time.sleep(0.3)
            
            if name:
                pyautogui.write(name, interval=0.05)
                pyautogui.press('enter')
                return {'success': True, 'message': f'Created folder {name}, sir.'}
            
            return {'success': True, 'message': 'New folder created, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not create folder.'}
    
    def rename_file(self, new_name: str = None) -> dict:
        """Rename selected file (F2)"""
        try:
            pyautogui.press('f2')
            time.sleep(0.2)
            
            if new_name:
                pyautogui.write(new_name, interval=0.05)
                pyautogui.press('enter')
                return {'success': True, 'message': f'Renamed to {new_name}, sir.'}
            
            return {'success': True, 'message': 'Ready to rename, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not rename.'}
    
    def delete_file(self) -> dict:
        """Delete selected file (Delete)"""
        try:
            pyautogui.press('delete')
            return {'success': True, 'message': 'File deleted, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not delete.'}
    
    def copy_path(self) -> dict:
        """Copy current path (Ctrl+L then Ctrl+C)"""
        try:
            pyautogui.hotkey('ctrl', 'l')
            time.sleep(0.2)
            pyautogui.hotkey('ctrl', 'c')
            return {'success': True, 'message': 'Path copied, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not copy path.'}
    
    def search(self, query: str) -> dict:
        """Search in Explorer (Ctrl+E then type)"""
        try:
            pyautogui.hotkey('ctrl', 'e')
            time.sleep(0.3)
            pyautogui.write(query, interval=0.05)
            return {'success': True, 'message': f'Searching for {query}, sir.'}
        except Exception as e:
            return {'success': False, 'message': 'Could not search.'}


# Singleton
_file_explorer_instance: Optional['FileExplorerControl'] = None


def get_file_explorer() -> FileExplorerControl:
    """Get file explorer singleton"""
    global _file_explorer_instance
    
    if _file_explorer_instance is None:
        _file_explorer_instance = FileExplorerControl()
    
    return _file_explorer_instance
