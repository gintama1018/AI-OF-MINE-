import time
import logging
import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

from jarvis.native_assistant.service_integration import ServiceIntegration
from jarvis.native_assistant.context_engine import get_context_engine

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

def test_full_system():
    print("🚀 Starting Full System Capability Test...")
    print("   (Please do not touch the mouse/keyboard during this test)")
    
    try:
        # Initialize Service
        service = ServiceIntegration()
        context = get_context_engine()
        
        # Give context engine time to start monitoring
        time.sleep(2)
        
        # --- Test 1: System & Context Awareness ---
        print("\n🧪 1. Testing System & Context Awareness")
        print("   Action: Opening Notepad...")
        service.execute_command("open notepad")
        time.sleep(3)
        
        # Check Context
        active_app = context.get_active_app()
        print(f"   🔍 Detected Active App: {active_app}")
        
        if active_app and "notepad" in active_app.lower():
            print("   ✅ Context Engine: SUCCESS (Identified Notepad)")
        else:
            print(f"   ⚠️ Context Engine: WARNING (Expected Notepad, got {active_app})")
            
        # --- Test 2: Input Simulation ---
        print("\n🧪 2. Testing Input Simulation")
        print("   Action: Typing text...")
        service.execute_command("type Hello from JARVIS Full System Test!")
        time.sleep(1)
        print("   ✅ Input Controller: Executed")
        
        # --- Test 3: Browser Control ---
        print("\n🧪 3. Testing Browser Control")
        print("   Action: Opening Chrome and Searching...")
        service.execute_command("open chrome")
        time.sleep(3)
        service.execute_command("search for jarvis iron man interface")
        time.sleep(4) # Wait for page load
        
        print("   Action: Scrolling down...")
        service.execute_command("scroll down")
        time.sleep(1)
        print("   ✅ Browser Automation: Executed")
        
        # --- Test 4: Office Automation (Excel) ---
        print("\n🧪 4. Testing Excel Automation")
        print("   Action: Opening Excel...")
        service.execute_command("open excel")
        time.sleep(5) # Excel takes time to load
        
        print("   Action: Writing to cell...")
        service.execute_command("write Verified by JARVIS")
        time.sleep(1)
        print("   ✅ Office Automation: Executed")
        
        # --- Test 5: Cleanup (System) ---
        print("\n🧪 5. Testing System Cleanup")
        print("   Action: Muting volume...")
        service.execute_command("mute volume")
        time.sleep(1)
        service.execute_command("mute volume") # Unmute
        print("   ✅ System Control: Executed")
        
        print("\n🎉 FULL SYSTEM TEST COMPLETE")
        print("   Please check the open windows to verify actions.")
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_full_system()
