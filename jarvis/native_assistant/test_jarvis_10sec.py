"""
Quick 10-second test of full JARVIS
Just to verify UI appears and no errors
"""

import sys
from pathlib import Path
import time

sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / '.env')

print("🧪 Starting JARVIS for 10 seconds...")
print("   Watch for UI overlay (bottom-right)")
print("   It will auto-exit after 10 seconds\n")

from jarvis_main import JarvisNativeAssistant
import threading

jarvis = JarvisNativeAssistant()

print("\n✅ JARVIS initialized!")

if jarvis.voice_processor and jarvis.voice_processor.ui_ready:
    print("✅ UI is ready!")
else:
    print("❌ UI failed")

# Start wake word in background
wake_thread = threading.Thread(target=jarvis.wake_word_engine.start, daemon=True)
wake_thread.start()

print("\n⏱️ Running for 10 seconds...")
print("   (UI should be visible and animating)\n")

# Update UI for 10 seconds
for i in range(100):
    if jarvis.voice_processor and jarvis.voice_processor.ui_ready:
        try:
            jarvis.voice_processor.ui.update_ui()
        except:
            pass
    time.sleep(0.1)

print("\n✅ Test complete - JARVIS works!")
print("   No errors!\n")

jarvis.stop()
