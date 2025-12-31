"""
Run quick non-interactive tests against jarvis_ultimate_working.process_command
This script stubs the UI and prevents launching/killing apps so it is safe to run.
"""
import sys
import types
from pathlib import Path

# Add repo root to path
sys.path.append(str(Path(__file__).parent.parent))

# 1) Create a stub for jarvis_ui_pyqt6 to avoid opening a GUI
stub = types.ModuleType("jarvis_ui_pyqt6")
class _StubReactor:
    def __init__(self):
        class _Signal:
            def connect(self, fn):
                self._fn = fn
        self.clicked = _Signal()

class _StubUI:
    def __init__(self):
        self.reactor = _StubReactor()
    def set_state(self, state, **kwargs):
        # No-op for testing
        pass
    def show(self):
        pass

stub.JarvisUIQt = _StubUI
sys.modules['jarvis_ui_pyqt6'] = stub

# 2) Monkeypatch subprocess to avoid launching apps
import subprocess
_real_popen = subprocess.Popen
_real_run = subprocess.run

def _fake_popen(*args, **kwargs):
    print(f"[TEST STUB] subprocess.Popen called with: {args[0] if args else args}")
    class DummyPopen:
        def __init__(self):
            self.pid = 0
    return DummyPopen()

def _fake_run(*args, **kwargs):
    print(f"[TEST STUB] subprocess.run called with: {args[0] if args else args}")
    class DummyCompleted:
        def __init__(self):
            self.returncode = 0
            self.stdout = b''
            self.stderr = b''
    return DummyCompleted()

subprocess.Popen = _fake_popen
subprocess.run = _fake_run

# 3) Import the working Jarvis module and instantiate
print("\n== Loading jarvis_ultimate_working ==\n")
try:
    import jarvis_ultimate_working as juw
except Exception as e:
    print(f"ERROR importing jarvis_ultimate_working: {e}")
    raise

# Instantiate with app=None (UI is stubbed)
print("Instantiating JARVISUltimate (stubbed UI)")
app = None
jarvis = juw.JARVISUltimate(app)

# 4) Run a series of test commands (non-destructive where possible)
commands = [
    "Hello",
    "What time is it",
    "CPU usage",
    "Memory usage",
    "Disk usage",
    "Battery status",
    "Open Chrome",
    "Close Chrome",
]

print("\n== Running command tests ==\n")
for cmd in commands:
    print(f">>> Command: {cmd}")
    try:
        resp = jarvis.process_command(cmd)
        print(f"    Response: {resp}\n")
    except Exception as e:
        print(f"    ERROR while processing: {e}\n")

# 5) Restore subprocess originals to be safe
subprocess.Popen = _real_popen
subprocess.run = _real_run

print("\n== TEST RUN COMPLETE ==\n")
