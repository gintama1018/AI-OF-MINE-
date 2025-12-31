"""
🖥️ JARVIS Application Control Module
Launch, close, focus, and manage applications
"""

import subprocess
import time
from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum


class WindowState(Enum):
    """Window states"""
    NORMAL = "normal"
    MINIMIZED = "minimized"
    MAXIMIZED = "maximized"
    HIDDEN = "hidden"


@dataclass
class Application:
    """Running application info"""
    name: str
    pid: int
    window_title: str
    hwnd: Optional[int] = None
    state: WindowState = WindowState.NORMAL


class ApplicationController:
    """
    Control Windows applications
    
    Features:
    - Launch applications
    - Close applications (graceful and forced)
    - Focus windows
    - Minimize/maximize/restore
    - Get running applications
    - Detect active window
    """
    
    def __init__(self):
        """Initialize application controller"""
        try:
            import win32gui
            import win32con
            import win32process
            import psutil
            
            self.win32gui = win32gui
            self.win32con = win32con
            self.win32process = win32process
            self.psutil = psutil
            self.available = True
            
            print("🖥️  Application Controller initialized")
            
        except ImportError as e:
            print(f"⚠️  Missing dependencies: {e}")
            print("   Run: pip install pywin32 psutil")
            self.available = False
    
    def launch_app(self, app_path: str, args: List[str] = None) -> bool:
        """
        Launch an application
        
        Args:
            app_path: Path to executable or app name
            args: Command line arguments
        
        Returns:
            Success status
        """
        if args is None:
            args = []
        
        print(f"🚀 Launching: {app_path}")
        
        try:
            # Try to launch
            command = [app_path] + args
            subprocess.Popen(command)
            
            time.sleep(1)  # Wait for app to start
            print(f"✅ Launched: {app_path}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to launch {app_path}: {e}")
            return False
    
    def launch_by_name(self, app_name: str) -> bool:
        """
        Launch app by common name (e.g., 'chrome', 'notepad')
        
        Args:
            app_name: Application name
        
        Returns:
            Success status
        """
        # Common application paths
        apps = {
            'chrome': 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
            'edge': 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
            'firefox': 'C:\\Program Files\\Mozilla Firefox\\firefox.exe',
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'explorer': 'explorer.exe',
            'cmd': 'cmd.exe',
            'powershell': 'powershell.exe',
            'vscode': 'C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe',
            'word': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE',
            'excel': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE',
            'outlook': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\OUTLOOK.EXE',
        }
        
        app_name_lower = app_name.lower()
        
        if app_name_lower in apps:
            return self.launch_app(apps[app_name_lower])
        else:
            # Try as direct command
            return self.launch_app(app_name)
    
    def close_app(self, app_name: str, force: bool = False) -> bool:
        """
        Close application by name
        
        Args:
            app_name: Application name or window title
            force: Force kill if graceful close fails
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        print(f"🛑 Closing: {app_name}")
        
        try:
            # Find process by name
            for proc in self.psutil.process_iter(['name', 'pid']):
                if app_name.lower() in proc.info['name'].lower():
                    pid = proc.info['pid']
                    
                    if force:
                        proc.kill()
                        print(f"⚡ Force killed: {app_name} (PID: {pid})")
                    else:
                        proc.terminate()
                        print(f"✅ Closed: {app_name} (PID: {pid})")
                    
                    return True
            
            print(f"⚠️  Application not found: {app_name}")
            return False
            
        except Exception as e:
            print(f"❌ Failed to close {app_name}: {e}")
            return False
    
    def get_running_apps(self) -> List[Application]:
        """
        Get list of running applications
        
        Returns:
            List of running apps
        """
        if not self.available:
            return []
        
        apps = []
        
        try:
            for proc in self.psutil.process_iter(['name', 'pid']):
                try:
                    # Get window titles for processes
                    def callback(hwnd, hwnds):
                        if self.win32gui.IsWindowVisible(hwnd):
                            _, pid = self.win32process.GetWindowThreadProcessId(hwnd)
                            if pid == proc.info['pid']:
                                title = self.win32gui.GetWindowText(hwnd)
                                if title:
                                    hwnds.append((hwnd, title))
                        return True
                    
                    hwnds = []
                    self.win32gui.EnumWindows(callback, hwnds)
                    
                    for hwnd, title in hwnds:
                        apps.append(Application(
                            name=proc.info['name'],
                            pid=proc.info['pid'],
                            window_title=title,
                            hwnd=hwnd
                        ))
                        
                except Exception:
                    continue
            
            print(f"📋 Found {len(apps)} running applications")
            return apps
            
        except Exception as e:
            print(f"❌ Error getting running apps: {e}")
            return []
    
    def get_active_window(self) -> Optional[Application]:
        """
        Get currently active window
        
        Returns:
            Active application or None
        """
        if not self.available:
            return None
        
        try:
            hwnd = self.win32gui.GetForegroundWindow()
            title = self.win32gui.GetWindowText(hwnd)
            _, pid = self.win32process.GetWindowThreadProcessId(hwnd)
            
            process = self.psutil.Process(pid)
            
            return Application(
                name=process.name(),
                pid=pid,
                window_title=title,
                hwnd=hwnd
            )
            
        except Exception as e:
            print(f"❌ Error getting active window: {e}")
            return None
    
    def focus_window(self, window_title: str) -> bool:
        """
        Bring window to foreground
        
        Args:
            window_title: Window title (partial match)
        
        Returns:
            Success status
        """
        if not self.available:
            return False
        
        print(f"🎯 Focusing window: {window_title}")
        
        try:
            def callback(hwnd, result):
                if self.win32gui.IsWindowVisible(hwnd):
                    title = self.win32gui.GetWindowText(hwnd)
                    if window_title.lower() in title.lower():
                        self.win32gui.ShowWindow(hwnd, self.win32con.SW_RESTORE)
                        self.win32gui.SetForegroundWindow(hwnd)
                        result.append(hwnd)
                return True
            
            result = []
            self.win32gui.EnumWindows(callback, result)
            
            if result:
                print(f"✅ Focused window: {window_title}")
                return True
            else:
                print(f"⚠️  Window not found: {window_title}")
                return False
                
        except Exception as e:
            print(f"❌ Failed to focus window: {e}")
            return False
    
    def minimize_window(self, window_title: str) -> bool:
        """Minimize window"""
        if not self.available:
            return False
        
        print(f"➖ Minimizing: {window_title}")
        
        try:
            def callback(hwnd, result):
                if self.win32gui.IsWindowVisible(hwnd):
                    title = self.win32gui.GetWindowText(hwnd)
                    if window_title.lower() in title.lower():
                        self.win32gui.ShowWindow(hwnd, self.win32con.SW_MINIMIZE)
                        result.append(hwnd)
                return True
            
            result = []
            self.win32gui.EnumWindows(callback, result)
            
            if result:
                print(f"✅ Minimized: {window_title}")
                return True
            else:
                print(f"⚠️  Window not found: {window_title}")
                return False
                
        except Exception as e:
            print(f"❌ Failed to minimize: {e}")
            return False
    
    def maximize_window(self, window_title: str) -> bool:
        """Maximize window"""
        if not self.available:
            return False
        
        print(f"➕ Maximizing: {window_title}")
        
        try:
            def callback(hwnd, result):
                if self.win32gui.IsWindowVisible(hwnd):
                    title = self.win32gui.GetWindowText(hwnd)
                    if window_title.lower() in title.lower():
                        self.win32gui.ShowWindow(hwnd, self.win32con.SW_MAXIMIZE)
                        result.append(hwnd)
                return True
            
            result = []
            self.win32gui.EnumWindows(callback, result)
            
            if result:
                print(f"✅ Maximized: {window_title}")
                return True
            else:
                print(f"⚠️  Window not found: {window_title}")
                return False
                
        except Exception as e:
            print(f"❌ Failed to maximize: {e}")
            return False


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     🖥️  JARVIS APP CONTROL DEMO 🖥️              ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    controller = ApplicationController()
    
    if controller.available:
        print("\n✅ Application Controller ready!")
        
        # Demo: Get running apps
        print("\n📋 Running Applications:")
        apps = controller.get_running_apps()
        for app in apps[:10]:  # Show first 10
            print(f"  • {app.name} - {app.window_title[:50]}")
        
        # Demo: Get active window
        print("\n🎯 Active Window:")
        active = controller.get_active_window()
        if active:
            print(f"  • {active.name} - {active.window_title}")
        
        print("\n💡 Usage Examples:")
        print("  controller.launch_by_name('chrome')")
        print("  controller.focus_window('Chrome')")
        print("  controller.minimize_window('Chrome')")
        print("  controller.close_app('chrome')")
    else:
        print("\n⚠️  Install dependencies: pip install pywin32 psutil")
