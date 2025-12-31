"""
🖥️ Window Monitor Service
Tracks active window changes in real-time using Windows API
"""

import threading
import time
import logging
import win32gui
import win32process
import psutil
from typing import Optional, Callable, Dict

logger = logging.getLogger(__name__)

class WindowMonitor:
    """
    Monitors active window changes in background thread
    Provides real-time updates on what user is doing
    """
    
    def __init__(self, callback: Optional[Callable] = None):
        """
        Initialize window monitor
        
        Args:
            callback: Function to call on window change (receives dict)
        """
        self.callback = callback
        self.is_running = False
        self.thread = None
        self.last_hwnd = 0
        self.monitor_interval = 0.5  # Check every 500ms
        
        # Cache process names to reduce overhead
        self.process_cache = {}
        
    def start(self):
        """Start monitoring in background"""
        if self.is_running:
            return
            
        self.is_running = True
        self.thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.thread.start()
        logger.info("👀 Window monitor started")
        
    def stop(self):
        """Stop monitoring"""
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=1.0)
        logger.info("🛑 Window monitor stopped")
        
    def get_active_window_info(self) -> Dict:
        """Get current active window details"""
        try:
            hwnd = win32gui.GetForegroundWindow()
            return self._get_window_details(hwnd)
        except Exception as e:
            logger.error(f"Error getting active window: {e}")
            return {}
            
    def _monitor_loop(self):
        """Main monitoring loop"""
        while self.is_running:
            try:
                hwnd = win32gui.GetForegroundWindow()
                
                if hwnd != self.last_hwnd:
                    # Window changed!
                    self.last_hwnd = hwnd
                    details = self._get_window_details(hwnd)
                    
                    if details and self.callback:
                        self.callback(details)
                        
            except Exception as e:
                logger.debug(f"Monitor loop error: {e}")
                
            time.sleep(self.monitor_interval)
            
    def _get_window_details(self, hwnd) -> Dict:
        """Extract details for a window handle"""
        if not hwnd:
            return {}
            
        try:
            # Get window title
            title = win32gui.GetWindowText(hwnd)
            if not title:
                return {}
                
            # Get process ID
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            
            # Get process name (check cache first)
            app_name = self.process_cache.get(pid)
            
            if not app_name:
                try:
                    process = psutil.Process(pid)
                    app_name = process.name().lower().replace('.exe', '')
                    self.process_cache[pid] = app_name
                except psutil.NoSuchProcess:
                    return {}
            
            return {
                'hwnd': hwnd,
                'app_name': app_name,
                'title': title,
                'pid': pid,
                'timestamp': time.time()
            }
            
        except Exception as e:
            logger.debug(f"Error getting details for hwnd {hwnd}: {e}")
            return {}

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    
    def on_change(info):
        print(f"🔄 Switch: {info.get('app_name')} - {info.get('title')}")
        
    monitor = WindowMonitor(callback=on_change)
    monitor.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        monitor.stop()
