"""
Test automation system directly
"""
import sys
from pathlib import Path

# Add parent path
sys.path.append(str(Path(__file__).parent.parent))

print("="*60)
print("🧪 TESTING AUTOMATION SYSTEM")
print("="*60)

# Test imports
print("\n1️⃣ Testing imports...")
try:
    from services.automation.jarvis_advanced import JARVISAdvanced
    print("   ✅ jarvis_advanced")
except Exception as e:
    print(f"   ❌ jarvis_advanced: {e}")

try:
    from services.automation.app_control import AppControl
    print("   ✅ app_control")
except Exception as e:
    print(f"   ❌ app_control: {e}")

try:
    from services.automation.file_manager import FileManager
    print("   ✅ file_manager")
except Exception as e:
    print(f"   ❌ file_manager: {e}")

try:
    from services.automation.system_monitor import SystemMonitor
    print("   ✅ system_monitor")
except Exception as e:
    print(f"   ❌ system_monitor: {e}")

# Test system monitor
print("\n2️⃣ Testing System Monitor...")
try:
    from services.automation.system_monitor import SystemMonitor
    monitor = SystemMonitor()
    
    cpu = monitor.get_cpu_info()
    print(f"   CPU: {cpu['usage_percent']}%")
    
    mem = monitor.get_memory_info()
    print(f"   RAM: {mem['usage_percent']}%, {mem['available_gb']:.1f} GB available")
    
    print("   ✅ System Monitor working!")
except Exception as e:
    print(f"   ❌ System Monitor failed: {e}")

# Test app control
print("\n3️⃣ Testing App Control...")
try:
    from services.automation.app_control import AppControl
    app_ctrl = AppControl()
    print("   ✅ App Control initialized")
    # Don't actually open apps in test
except Exception as e:
    print(f"   ❌ App Control failed: {e}")

print("\n" + "="*60)
print("✅ AUTOMATION TEST COMPLETE")
print("="*60)
