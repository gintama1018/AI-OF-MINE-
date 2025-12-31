"""
Windows Service Wrapper
Allows JARVIS to run as a Windows background service
Auto-starts with system, runs 24/7
"""

import win32serviceutil
import win32service
import win32event
import servicemanager
import socket
import sys
import os
from pathlib import Path

# Add to path
sys.path.append(str(Path(__file__).parent))

from jarvis_main import JarvisNativeAssistant


class JarvisWindowsService(win32serviceutil.ServiceFramework):
    """Windows Service for JARVIS Native Assistant"""
    
    _svc_name_ = "JarvisAssistant"
    _svc_display_name_ = "JARVIS AI Assistant"
    _svc_description_ = "Native AI assistant with wake-word detection - Always listening for 'Hey Jarvis'"
    
    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.stop_event = win32event.CreateEvent(None, 0, 0, None)
        self.jarvis = None
        socket.setdefaulttimeout(60)
    
    def SvcStop(self):
        """Stop the service"""
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.stop_event)
        
        if self.jarvis:
            self.jarvis.stop()
    
    def SvcDoRun(self):
        """Run the service"""
        servicemanager.LogMsg(
            servicemanager.EVENTLOG_INFORMATION_TYPE,
            servicemanager.PYS_SERVICE_STARTED,
            (self._svc_name_, '')
        )
        
        try:
            # Initialize and start JARVIS
            self.jarvis = JarvisNativeAssistant()
            self.jarvis.start()
            
        except Exception as e:
            servicemanager.LogErrorMsg(f"JARVIS service error: {e}")


if __name__ == '__main__':
    if len(sys.argv) == 1:
        servicemanager.Initialize()
        servicemanager.PrepareToHostSingle(JarvisWindowsService)
        servicemanager.StartServiceCtrlDispatcher()
    else:
        win32serviceutil.HandleCommandLine(JarvisWindowsService)
