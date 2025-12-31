"""
🌐 Browser Tracker Service
Tracks active tabs and URLs in Chrome/Edge using UI Automation
"""

import logging
import uiautomation as auto
from typing import Optional, Dict

logger = logging.getLogger(__name__)

class BrowserTracker:
    """
    Extracts context from web browsers (Chrome, Edge)
    Gets current URL and Tab Title
    """
    
    def __init__(self):
        self.supported_browsers = ['chrome', 'msedge']
        
    def get_context(self, hwnd: int, app_name: str) -> Dict:
        """
        Get browser context (URL, Title)
        
        Args:
            hwnd: Window handle
            app_name: Process name (chrome, msedge)
            
        Returns:
            Dict with url, title, etc.
        """
        if app_name not in self.supported_browsers:
            return {}
            
        try:
            # Connect to the browser window
            browser_window = auto.ControlFromHandle(hwnd)
            
            # 1. Get URL from Address Bar (Omnibox)
            # Chrome/Edge usually have an Edit control named "Address and search bar"
            address_bar = browser_window.EditControl(Name="Address and search bar")
            
            if not address_bar.Exists(0, 0):
                # Fallback for some versions
                address_bar = browser_window.EditControl(AutomationId="OmniboxViewViews")
            
            url = None
            if address_bar.Exists(0, 0):
                # GetValuePattern is most reliable for Edit controls
                url = address_bar.GetValuePattern().Value
                
                # Clean up URL
                if url and not url.startswith('http'):
                    url = 'https://' + url
            
            # 2. Get Active Tab Title
            # Usually the window name is "Tab Title - Browser Name"
            full_title = browser_window.Name
            title = full_title.split(' - ')[0] if ' - ' in full_title else full_title
            
            return {
                'url': url,
                'title': title,
                'browser': app_name
            }
            
        except Exception as e:
            logger.debug(f"Error getting browser context: {e}")
            return {}

if __name__ == "__main__":
    # Test
    import time
    import win32gui
    import win32process
    import psutil
    
    tracker = BrowserTracker()
    
    print("Open Chrome/Edge and switch to it...")
    time.sleep(3)
    
    hwnd = win32gui.GetForegroundWindow()
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    proc = psutil.Process(pid)
    name = proc.name().replace('.exe', '')
    
    print(f"Testing with {name}...")
    ctx = tracker.get_context(hwnd, name)
    print(f"Context: {ctx}")
