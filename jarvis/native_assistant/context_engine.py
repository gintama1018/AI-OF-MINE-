"""
🎯 Context Engine - Active App/Window State Management
Maintains conversation context and active app state
"""

import logging
import time
import sys
from typing import Optional, Dict
from pathlib import Path
import json

# Add parent directory to path to find services
sys.path.append(str(Path(__file__).parent.parent))

from services.context.window_monitor import WindowMonitor
from services.context.browser_tracker import BrowserTracker
from services.context.explorer_tracker import ExplorerTracker

logger = logging.getLogger(__name__)


class ContextEngine:
    """
    Professional context management
    - Tracks active app
    - Maintains conversation state
    - 30-second timeout
    - Persistence across sessions
    """
    
    def __init__(self):
        logger.info("🎯 Initializing Context Engine...")
        
        self.active_app: Optional[str] = None
        self.active_hwnd: Optional[int] = None
        self.last_command: Optional[str] = None
        self.last_content: Optional[str] = None  # URL, file path, etc.
        self.last_active_time: float = 0
        self.timeout: int = 60  # Increased timeout
        
        # Extended Context
        self.current_url: Optional[str] = None
        self.current_path: Optional[str] = None
        self.selected_files: list = []
        self.window_title: Optional[str] = None
        
        # Conversation history
        self.conversation_history: list = []
        self.max_history: int = 20
        
        # Action history for undo/redo
        self.action_history: list = []
        
        # Context persistence
        self.context_file = Path.home() / ".jarvis" / "context.json"
        self.context_file.parent.mkdir(exist_ok=True)
        
        # Initialize Trackers
        self.browser_tracker = BrowserTracker()
        self.explorer_tracker = ExplorerTracker()
        
        # Start Window Monitor
        self.window_monitor = WindowMonitor(callback=self._on_window_change)
        self.window_monitor.start()
        
        # Load previous context
        self._load_context()
        
        logger.info("✅ Context Engine ready")
    
    def _on_window_change(self, info: Dict):
        """Callback when active window changes"""
        app_name = info.get('app_name', 'unknown')
        hwnd = info.get('hwnd')
        title = info.get('title')
        
        self.set_active_app(app_name, hwnd, title)
    
    def set_active_app(self, app_name: str, hwnd: int = None, content: str = None):
        """
        Set active app context
        
        Args:
            app_name: App name (chrome, explorer, etc.)
            hwnd: Window handle (optional)
            content: Content associated with app (URL, path)
        """
        self.active_app = app_name.lower()
        self.active_hwnd = hwnd
        self.window_title = content
        self.last_active_time = time.time()
        
        # Reset extended context
        self.current_url = None
        self.current_path = None
        self.selected_files = []
        
        # Enrich context based on app
        if self.active_app in ['chrome', 'msedge'] and hwnd:
            ctx = self.browser_tracker.get_context(hwnd, self.active_app)
            self.current_url = ctx.get('url')
            if ctx.get('title'):
                self.window_title = ctx.get('title')
            self.last_content = self.current_url
            
        elif self.active_app == 'explorer' and hwnd:
            ctx = self.explorer_tracker.get_context(hwnd)
            self.current_path = ctx.get('path')
            self.selected_files = ctx.get('selected_files', [])
            self.last_content = self.current_path
            
        elif content:
            self.last_content = content
        
        logger.info(f"✅ Context Updated: {self.active_app}")
        if self.current_url:
            logger.info(f"   🌐 URL: {self.current_url}")
        if self.current_path:
            logger.info(f"   📂 Path: {self.current_path}")
            
        self._save_context()
    
    def get_active_app(self) -> Optional[str]:
        """Get active app (if not expired)"""
        if self._is_expired():
            # Don't clear immediately, just return None for strict checks
            # self.clear() 
            return None
        return self.active_app
    
    def get_active_hwnd(self) -> Optional[int]:
        """Get active window handle"""
        if self._is_expired():
            return None
        return self.active_hwnd
        
    def get_last_content(self) -> Optional[str]:
        """Get last known content (URL, path)"""
        return self.last_content
    
    def get_context_snapshot(self) -> Dict:
        """Get full context snapshot"""
        return {
            'app': self.active_app,
            'title': self.window_title,
            'url': self.current_url,
            'path': self.current_path,
            'selected': self.selected_files,
            'hwnd': self.active_hwnd
        }
    
    def _is_expired(self) -> bool:
        """Check if context has expired"""
        if self.last_active_time == 0:
            return True
        return (time.time() - self.last_active_time) > self.timeout
    
    def update(self):
        """Update last active time (reset timeout)"""
        self.last_active_time = time.time()
    
    def clear(self):
        """Clear all context"""
        logger.info("🧹 Clearing context")
        self.active_app = None
        self.active_hwnd = None
        self.last_content = None
        self.current_url = None
        self.current_path = None
        self.selected_files = []
        self.last_active_time = 0
        self._save_context()
    
    def add_to_history(self, command: str, response: str):
        """Add command to conversation history"""
        self.conversation_history.append({
            'command': command,
            'response': response,
            'timestamp': time.time()
        })
        
        # Keep only last N commands
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]
        
        self.last_command = command
    
    def get_history(self, limit: int = 5) -> list:
        """Get recent conversation history"""
        return self.conversation_history[-limit:]
    
    def _save_context(self):
        """Save context to disk"""
        try:
            context_data = {
                'active_app': self.active_app,
                'last_active_time': self.last_active_time,
                'last_command': self.last_command,
                'last_content': self.last_content,
                'current_url': self.current_url,
                'current_path': self.current_path
            }
            
            with open(self.context_file, 'w') as f:
                json.dump(context_data, f)
        
        except Exception as e:
            logger.error(f"Failed to save context: {e}")
    
    def _load_context(self):
        """Load context from disk"""
        try:
            if self.context_file.exists():
                with open(self.context_file, 'r') as f:
                    data = json.load(f)
                
                self.active_app = data.get('active_app')
                self.last_active_time = data.get('last_active_time', 0)
                self.last_command = data.get('last_command')
                self.last_content = data.get('last_content')
                self.current_url = data.get('current_url')
                self.current_path = data.get('current_path')
                
                # Check if expired
                if self._is_expired():
                    self.clear()
                else:
                    logger.info(f"📂 Loaded context: {self.active_app}")
        
        except Exception as e:
            logger.error(f"Failed to load context: {e}")
    
    def get_status(self) -> Dict:
        """Get current context status"""
        return {
            'active_app': self.active_app,
            'active_hwnd': self.active_hwnd,
            'window_title': self.window_title,
            'last_command': self.last_command,
            'last_content': self.last_content,
            'current_url': self.current_url,
            'current_path': self.current_path,
            'selected_files': len(self.selected_files),
            'time_remaining': max(0, self.timeout - (time.time() - self.last_active_time)) if self.last_active_time > 0 else 0,
            'is_expired': self._is_expired()
        }


# Singleton
_context_engine_instance: Optional[ContextEngine] = None


def get_context_engine() -> ContextEngine:
    """Get context engine singleton"""
    global _context_engine_instance
    
    if _context_engine_instance is None:
        _context_engine_instance = ContextEngine()
    
    return _context_engine_instance
