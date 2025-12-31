import sys
import time
import logging
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

# Add path
sys.path.append(str(Path(__file__).parent / "jarvis" / "native_assistant"))

try:
    from service_integration import ServiceIntegration
except ImportError as e:
    print(f"Error importing modules: {e}")
    sys.exit(1)

def test_app_integration():
    print("🚀 Starting Application Integration Test...\n")
    
    # Initialize
    service = ServiceIntegration()
    
    # 1. Test Browser Control
    print("\n🧪 Test 1: Browser Control")
    print("   (Opening Google, New Tab, Closing Tab)")
    service.execute_command("search for jarvis ai")
    time.sleep(3)
    service.execute_command("new tab")
    time.sleep(2)
    service.execute_command("close tab")
    print("   ✅ Browser test complete")
    
    # 2. Test System Control
    print("\n🧪 Test 2: System Control")
    print("   (Muting Volume)")
    service.execute_command("mute volume")
    time.sleep(1)
    service.execute_command("mute volume") # Unmute
    print("   ✅ System test complete")
    
    # 3. Test Office Control (Word)
    print("\n🧪 Test 3: Office Control (Word)")
    print("   (Opening Word, Writing text)")
    result = service.execute_command("open word")
    if result and result['success']:
        time.sleep(3) # Wait for Word to load
        service.execute_command("write hello from jarvis application integration")
        print("   ✅ Office test complete")
    else:
        print("   ⚠️ Word not found or failed to open")

if __name__ == "__main__":
    test_app_integration()
