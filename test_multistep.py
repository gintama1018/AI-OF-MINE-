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
    from context_engine import ContextEngine
except ImportError as e:
    print(f"Error importing modules: {e}")
    sys.exit(1)

def test_multistep():
    print("🚀 Starting Multi-Step Command Test...\n")
    
    # Initialize
    integration = ServiceIntegration()
    
    # Test 1: Simple Chained Command
    command = "open notepad and type hello world"
    print(f"🧪 Test 1: '{command}'")
    
    result = integration.execute_command(command)
    print(f"📊 Result: {result}\n")
    
    if result and result['success']:
        print("✅ Test 1 Passed!")
    else:
        print("❌ Test 1 Failed")
        
    time.sleep(2)
    
    # Test 2: Context Awareness (Close it)
    # Note: 'close it' relies on context. Let's see if context was set.
    if integration.context_engine:
        active_app = integration.context_engine.get_active_app()
        print(f"🧐 Active Context: {active_app}")
        
        if active_app == 'notepad':
            command2 = "close notepad" # Using explicit name for safety in test, but 'close it' would be the goal
            print(f"🧪 Test 2: '{command2}'")
            result2 = integration.execute_command(command2)
            print(f"📊 Result: {result2}\n")
        else:
            print("⚠️ Context not set correctly to notepad")

if __name__ == "__main__":
    test_multistep()
