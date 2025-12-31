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
    from context_engine import get_context_engine
    from intent_parser import get_intent_parser
except ImportError as e:
    print(f"Error importing modules: {e}")
    sys.exit(1)

def test_context_awareness():
    print("🚀 Starting Deep Context Awareness Test...\n")
    
    # Initialize
    context_engine = get_context_engine()
    intent_parser = get_intent_parser()
    
    print("⏳ Waiting for Window Monitor to initialize...")
    time.sleep(2)
    
    # 1. Test Window Tracking
    print("\n🧪 Test 1: Real-time Window Tracking")
    print("   Please switch focus to a few different windows (Notepad, Chrome, Explorer)...")
    print("   Monitoring for 10 seconds...")
    
    start_time = time.time()
    last_app = None
    
    while time.time() - start_time < 10:
        current_app = context_engine.get_active_app()
        if current_app != last_app:
            print(f"   🔄 Detected App Switch: {current_app}")
            
            # Check for rich context
            snapshot = context_engine.get_context_snapshot()
            if snapshot.get('url'):
                print(f"      🌐 URL: {snapshot.get('url')}")
            if snapshot.get('path'):
                print(f"      📂 Path: {snapshot.get('path')}")
            if snapshot.get('selected'):
                print(f"      ✅ Selected: {snapshot.get('selected')}")
                
            last_app = current_app
        time.sleep(0.5)
        
    # 2. Test Context Resolution
    print("\n🧪 Test 2: Context Resolution ('Close it')")
    
    # Simulate active app
    print("   Simulating active app: 'notepad'")
    context_engine.set_active_app('notepad', 12345, 'Untitled - Notepad')
    
    command = "close it"
    print(f"   📝 Parsing command: '{command}'")
    
    intents = intent_parser.parse(command)
    if intents:
        intent = intents[0]
        print(f"   📊 Result: Action={intent.get('action')}, App={intent.get('app')}")
        
        if intent.get('app') == 'notepad':
            print("   ✅ SUCCESS: Resolved 'it' to 'notepad'")
        else:
            print("   ❌ FAILED: Did not resolve correctly")
    else:
        print("   ❌ FAILED: No intents parsed")

if __name__ == "__main__":
    test_context_awareness()
