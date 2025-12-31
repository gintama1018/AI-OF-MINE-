"""
🎯 FINAL INTEGRATION TEST
Start JARVIS and verify UI works with voice commands
"""

print("="*80)
print("🚀 STARTING FULL JARVIS WITH UI")
print("="*80)
print("\n📋 WHAT TO EXPECT:")
print("\n   1. UI overlay appears (bottom-right corner)")
print("   2. Says 'Hey Jarvis' to wake up")
print("   3. UI turns BLUE (active)")
print("   4. Speak your command")
print("   5. UI turns GREEN (listening)")
print("   6. UI turns ORANGE (processing)")
print("   7. UI turns BLUE (speaking response)")
print("\n💡 TRY THESE COMMANDS:")
print("   - 'Open calculator'")
print("   - 'Open Chrome'")
print("   - 'Search for Python tutorials'")
print("   - 'Open downloads folder'")
print("\n🎨 UI FEATURES:")
print("   ✓ Stays on top of ALL windows (PIP mode)")
print("   ✓ Drag anywhere to reposition")
print("   ✓ Animated pulsing orb")
print("   ✓ Shows your command and JARVIS response")
print("\n⚠️ PRESS Ctrl+C TO STOP JARVIS")
print("\n" + "="*80)

input("\nPress ENTER to start JARVIS...")

import sys
from pathlib import Path

# Setup
sys.path.insert(0, str(Path(__file__).parent))

# Load env
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / '.env')

# Import JARVIS
from jarvis_main import JarvisNativeAssistant

print("\n🤖 Initializing JARVIS...\n")

try:
    jarvis = JarvisNativeAssistant()
    
    if jarvis.voice_processor and jarvis.voice_processor.ui_ready:
        print("\n✅ UI OVERLAY ACTIVE!")
        print("   Look at bottom-right corner of your screen")
        print("   It should say: '💤 Say Hey Jarvis to activate'\n")
    else:
        print("\n⚠️ UI not available (but JARVIS will still work)\n")
    
    print("🎤 SAY 'HEY JARVIS' TO START!\n")
    
    jarvis.start()
    
except KeyboardInterrupt:
    print("\n\n👋 JARVIS stopped")
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
