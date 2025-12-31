"""
🪟 Window Manager - Focus-Aware Window Control
Professional window tracking and context management
"""

import logging
import time
from typing import Optional, Dict, List
import pyautogui
import subprocess

try:
    import win32gui
    import win32con
    import win32process
    HAS_WIN32 = True
except ImportError:
    HAS_WIN32 = False
    print("⚠️ win32gui not available - install with: pip install pywin32")

try:
    import pygetwindow as gw
    HAS_PYGETWINDOW = True
except ImportError:
    HAS_PYGETWINDOW = False

logger = logging.getLogger(__name__)


class WindowContext:
    """Represents an active window context"""
    
    def __init__(self, app_name: str, hwnd: int, title: str, process_name: str):
        self.app_name = app_name.lower()
        self.hwnd = hwnd
        self.title = title
        self.process_name = process_name
        self.last_active = time.time()
    
    def is_expired(self, timeout: int = 30) -> bool:
        """Check if context has expired (30s default)"""
        return (time.time() - self.last_active) > timeout
    
    def update(self):
        """Update last active timestamp"""
        self.last_active = time.time()


class WindowManager:
    """
    Professional window manager with focus-aware control
    - Tracks active windows
    - Routes commands to correct app
    - No more Start menu typing for everything!
    """
    
    def __init__(self):
        logger.info("🪟 Initializing Window Manager...")
        self.active_context: Optional[WindowContext] = None
        self.window_cache: Dict[str, WindowContext] = {}
        self.context_timeout = 30  # seconds
        logger.info("✅ Window Manager initialized")
    
    # ============================================================
    # WINDOW TRACKING
    # ============================================================
    
    def get_foreground_window(self) -> Optional[WindowContext]:
        """Get currently focused window"""
        if not HAS_WIN32:
            return None
        
        try:
            hwnd = win32gui.GetForegroundWindow()
            title = win32gui.GetWindowText(hwnd)
            
            # Get process name
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            process_name = self._get_process_name(pid)
            
            # Determine app name from process
            app_name = self._process_to_app_name(process_name)
            
            return WindowContext(app_name, hwnd, title, process_name)
        
        except Exception as e:
            logger.error(f"Failed to get foreground window: {e}")
            return None
    
    def _get_process_name(self, pid: int) -> str:
        """Get process name from PID"""
        try:
            import psutil
            process = psutil.Process(pid)
            return process.name()
        except:
            return "unknown"
    
    def _process_to_app_name(self, process_name: str) -> str:
        """Map process name to friendly app name"""
        process_lower = process_name.lower()
        
        mapping = {
            'chrome.exe': 'chrome',
            'msedge.exe': 'edge',
            'firefox.exe': 'firefox',
            'explorer.exe': 'explorer',
            'notepad.exe': 'notepad',
            'code.exe': 'vscode',
            'spotify.exe': 'spotify',
            'discord.exe': 'discord',
            'cmd.exe': 'cmd',
            'powershell.exe': 'powershell',
            'winword.exe': 'word',
            'excel.exe': 'excel',
            'devenv.exe': 'visual studio',
        }
        
        for proc, app in mapping.items():
            if proc in process_lower:
                return app
        
        # Fallback: remove .exe
        return process_lower.replace('.exe', '')
    
    def find_window_by_title(self, title_contains: str) -> Optional[WindowContext]:
        """Find window by title substring"""
        if not HAS_WIN32:
            return None
        
        def callback(hwnd, windows):
            if win32gui.IsWindowVisible(hwnd):
                window_title = win32gui.GetWindowText(hwnd)
                if title_contains.lower() in window_title.lower():
                    windows.append(hwnd)
            return True
        
        windows = []
        win32gui.EnumWindows(callback, windows)
        
        if windows:
            hwnd = windows[0]
            title = win32gui.GetWindowText(hwnd)
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            process_name = self._get_process_name(pid)
            app_name = self._process_to_app_name(process_name)
            
            return WindowContext(app_name, hwnd, title, process_name)
        
        return None
    
    def list_all_windows(self) -> List[WindowContext]:
        """List all visible windows"""
        if not HAS_WIN32:
            return []
        
        windows = []
        
        def callback(hwnd, _):
            if win32gui.IsWindowVisible(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if title:  # Only windows with titles
                    _, pid = win32process.GetWindowThreadProcessId(hwnd)
                    process_name = self._get_process_name(pid)
                    app_name = self._process_to_app_name(process_name)
                    windows.append(WindowContext(app_name, hwnd, title, process_name))
            return True
        
        win32gui.EnumWindows(callback, None)
        return windows
    
    # ============================================================
    # CONTEXT MANAGEMENT
    # ============================================================
    
    def set_active_context(self, app_name: str, hwnd: int = None):
        """
        Set active app context
        Future commands route to this app until timeout
        """
        if hwnd is None:
            # Auto-detect
            ctx = self.get_foreground_window()
            if ctx and ctx.app_name == app_name.lower():
                self.active_context = ctx
                logger.info(f"✅ Context set: {app_name}")
                return True
        else:
            title = win32gui.GetWindowText(hwnd) if HAS_WIN32 else ""
            _, pid = win32process.GetWindowThreadProcessId(hwnd) if HAS_WIN32 else (0, 0)
            process_name = self._get_process_name(pid)
            
            self.active_context = WindowContext(app_name, hwnd, title, process_name)
            logger.info(f"✅ Context set: {app_name} (hwnd: {hwnd})")
            return True
        
        return False
    
    def get_active_context(self) -> Optional[WindowContext]:
        """Get active context (if not expired)"""
        if self.active_context and not self.active_context.is_expired(self.context_timeout):
            return self.active_context
        
        # Context expired, clear it
        if self.active_context:
            logger.info(f"⏱️ Context expired: {self.active_context.app_name}")
            self.active_context = None
        
        return None
    
    def clear_context(self):
        """Clear active context"""
        self.active_context = None
        logger.info("🧹 Context cleared")
    
    def update_context(self):
        """Update context timestamp"""
        if self.active_context:
            self.active_context.update()
    
    # ============================================================
    # WINDOW CONTROL
    # ============================================================
    
    def bring_to_front(self, hwnd: int) -> bool:
        """Bring window to foreground"""
        if not HAS_WIN32:
            return False
        
        try:
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            win32gui.SetForegroundWindow(hwnd)
            logger.info(f"✅ Brought window to front: {hwnd}")
            return True
        except Exception as e:
            logger.error(f"Failed to bring window to front: {e}")
            return False
    
    def minimize_window(self, hwnd: int) -> bool:
        """Minimize window"""
        if not HAS_WIN32:
            return False
        
        try:
            win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)
            logger.info(f"✅ Minimized window: {hwnd}")
            return True
        except Exception as e:
            logger.error(f"Failed to minimize: {e}")
            return False
    
    def maximize_window(self, hwnd: int) -> bool:
        """Maximize window"""
        if not HAS_WIN32:
            return False
        
        try:
            win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
            logger.info(f"✅ Maximized window: {hwnd}")
            return True
        except Exception as e:
            logger.error(f"Failed to maximize: {e}")
            return False
    
    def restore_window(self, hwnd: int) -> bool:
        """Restore window"""
        if not HAS_WIN32:
            return False
        
        try:
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            logger.info(f"✅ Restored window: {hwnd}")
            return True
        except Exception as e:
            logger.error(f"Failed to restore: {e}")
            return False
    
    def close_window(self, hwnd: int) -> bool:
        """Close window"""
        if not HAS_WIN32:
            return False
        
        try:
            win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)
            logger.info(f"✅ Closed window: {hwnd}")
            return True
        except Exception as e:
            logger.error(f"Failed to close: {e}")
            return False
    
    # ============================================================
    # SMART APP ROUTING
    # ============================================================
    
    def route_command(self, command: str, app_hint: str = None) -> Optional[WindowContext]:
        """
        PROFESSIONAL ROUTING LOGIC
        
        Priority:
        1. Active context (if not expired)
        2. App hint from command
        3. Foreground window
        
        Returns target window context
        """
        # Priority 1: Active Context
        ctx = self.get_active_context()
        if ctx:
            logger.info(f"🎯 Routing to active context: {ctx.app_name}")
            return ctx
        
        # Priority 2: App hint
        if app_hint:
            windows = self.list_all_windows()
            for w in windows:
                if app_hint.lower() in w.app_name or app_hint.lower() in w.title.lower():
                    logger.info(f"🎯 Routing to hinted app: {w.app_name}")
                    return w
        
        # Priority 3: Foreground window
        fg = self.get_foreground_window()
        if fg:
            logger.info(f"🎯 Routing to foreground: {fg.app_name}")
            return fg
        
        logger.warning("⚠️ No routing target found - will fallback to system")
        return None
    
    def switch_to_app(self, app_name: str) -> bool:
        """Switch to app window (bring to front)"""
        windows = self.list_all_windows()
        
        for w in windows:
            if app_name.lower() in w.app_name or app_name.lower() in w.title.lower():
                success = self.bring_to_front(w.hwnd)
                if success:
                    self.set_active_context(w.app_name, w.hwnd)
                return success
        
        logger.warning(f"App not found: {app_name}")
        return False


# Singleton
_window_manager_instance: Optional[WindowManager] = None


def get_window_manager() -> WindowManager:
    """Get window manager singleton"""
    global _window_manager_instance
    
    if _window_manager_instance is None:
        _window_manager_instance = WindowManager()
    
    return _window_manager_instance
