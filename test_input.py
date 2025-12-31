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

def test_input_simulation():
    print("🚀 Starting Input Simulation Test...\n")
    
    # Initialize
    service = ServiceIntegration()
    
    print("⏳ Please open a text editor (Notepad) and focus it.")
    print("   Test starting in 5 seconds...")
    time.sleep(5)
    
    # 1. Test Typing
    print("\n🧪 Test 1: Typing")
    cmd = "type hello from jarvis input test"
    print(f"   📝 Executing: '{cmd}'")
    result = service.execute_command(cmd)
    print(f"   ✅ Result: {result}")
    
    time.sleep(1)
    
    # 2. Test Scrolling
    print("\n🧪 Test 2: Scrolling")
    cmd = "scroll down"
    print(f"   📝 Executing: '{cmd}'")
    result = service.execute_command(cmd)
    print(f"   ✅ Result: {result}")
    
    time.sleep(1)
    
    # 3. Test Copy/Paste (Simulated)
    print("\n🧪 Test 3: Copy/Paste")
    print("   (Simulating Ctrl+A, Ctrl+C, End, Enter, Ctrl+V)")
    
    # We can't easily test copy/paste via voice command without selecting text first,
    # so we'll use the input controller directly for this part of the test to verify the low-level function.
    try:
        ctrl = service.input_controller
        ctrl.press_hotkey(['ctrl', 'a'])
        time.sleep(0.5)
        ctrl.press_hotkey(['ctrl', 'c'])
        time.sleep(0.5)
        ctrl.press_key('right') # Deselect
        time.sleep(0.5)
        ctrl.press_key('enter')
        time.sleep(0.5)
        ctrl.type_text("Copied content: ")
        ctrl.press_hotkey(['ctrl', 'v'])
        print("   ✅ Copy/Paste sequence executed")
    except Exception as e:
        print(f"   ❌ Copy/Paste failed: {e}")

if __name__ == "__main__":
    test_input_simulation()
