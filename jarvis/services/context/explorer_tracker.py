"""
📂 Explorer Tracker Service
Tracks current folder and selected files in Windows File Explorer
"""

import logging
import win32com.client
from typing import Optional, Dict, List
from urllib.parse import unquote, urlparse

logger = logging.getLogger(__name__)

class ExplorerTracker:
    """
    Extracts context from Windows File Explorer
    Gets current path and selected files
    """
    
    def __init__(self):
        pass
        
    def get_context(self, hwnd: int) -> Dict:
        """
        Get Explorer context (Current Path, Selected Files)
        
        Args:
            hwnd: Window handle
            
        Returns:
            Dict with path, selected_files
        """
        try:
            shell = win32com.client.Dispatch("Shell.Application")
            
            for window in shell.Windows():
                if window.HWND == hwnd:
                    # Found the matching window!
                    
                    # 1. Get Current Path
                    # LocationURL is like file:///C:/Users/Name/Documents
                    raw_url = window.LocationURL
                    current_path = self._parse_file_url(raw_url)
                    
                    # 2. Get Selected Files
                    selected_files = []
                    try:
                        # SelectedItems() returns a collection
                        for item in window.Document.SelectedItems():
                            selected_files.append(item.Path)
                    except:
                        pass
                    
                    return {
                        'path': current_path,
                        'selected_files': selected_files,
                        'folder_name': window.LocationName
                    }
            
            return {}
            
        except Exception as e:
            logger.debug(f"Error getting explorer context: {e}")
            return {}
            
    def _parse_file_url(self, url: str) -> str:
        """Convert file:/// URL to local path"""
        if not url:
            return ""
            
        # Remove protocol
        path = url.replace('file:///', '')
        
        # URL decode (replace %20 with space, etc.)
        path = unquote(path)
        
        # Fix slashes
        path = path.replace('/', '\\')
        
        return path

if __name__ == "__main__":
    # Test
    import time
    import win32gui
    
    tracker = ExplorerTracker()
    
    print("Open File Explorer and switch to it...")
    time.sleep(3)
    
    hwnd = win32gui.GetForegroundWindow()
    print(f"Testing with HWND {hwnd}...")
    
    ctx = tracker.get_context(hwnd)
    print(f"Context: {ctx}")
