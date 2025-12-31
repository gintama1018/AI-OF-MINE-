"""
🌐 Browser Automation Service
Controls Chrome/Edge using UI Automation and Keyboard Shortcuts
"""

import logging
import time
import webbrowser
import uiautomation as auto
from typing import Optional

logger = logging.getLogger(__name__)

class BrowserAutomation:
    """
    Controls web browsers (Chrome, Edge)
    """
    
    def __init__(self):
        self.supported_browsers = ['chrome', 'msedge']
        
    def open_url(self, url: str):
        """Open URL in default browser"""
        if not url.startswith('http'):
            url = 'https://' + url
        webbrowser.open(url)
        logger.info(f"🌐 Opening URL: {url}")

    def google_search(self, query: str):
        """Search Google"""
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        logger.info(f"🔍 Searching: {query}")

    def new_tab(self):
        """Open new tab (Ctrl+T)"""
        self._send_hotkey('ctrl', 't')
        logger.info("🌐 New Tab")

    def close_tab(self):
        """Close current tab (Ctrl+W)"""
        self._send_hotkey('ctrl', 'w')
        logger.info("🌐 Closed Tab")

    def next_tab(self):
        """Switch to next tab (Ctrl+Tab)"""
        self._send_hotkey('ctrl', 'tab')
        logger.info("🌐 Next Tab")

    def prev_tab(self):
        """Switch to previous tab (Ctrl+Shift+Tab)"""
        # uiautomation doesn't support 3-key hotkeys easily in all versions, 
        # but we can use SendKeys or just rely on the input controller if we had access to it.
        # For now, let's use auto.SendKeys
        auto.SendKeys('{Ctrl}{Shift}{Tab}')
        logger.info("🌐 Previous Tab")

    def refresh(self):
        """Refresh page (F5)"""
        auto.SendKeys('{F5}')
        logger.info("🌐 Refresh")

    def go_back(self):
        """Go back (Alt+Left)"""
        auto.SendKeys('{Alt}{Left}')
        logger.info("🌐 Go Back")

    def go_forward(self):
        """Go forward (Alt+Right)"""
        auto.SendKeys('{Alt}{Right}')
        logger.info("🌐 Go Forward")
        
    def _send_hotkey(self, mod, key):
        """Send hotkey using uiautomation"""
        # Map modifiers
        mod_map = {
            'ctrl': '{Ctrl}',
            'alt': '{Alt}',
            'shift': '{Shift}'
        }
        
        keys = f"{mod_map.get(mod, '')}{key}"
        auto.SendKeys(keys)

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    browser = BrowserAutomation()
    
    print("Testing browser control in 3 seconds...")
    time.sleep(3)
    
    browser.new_tab()
    time.sleep(1)
    browser.google_search("hello world")
