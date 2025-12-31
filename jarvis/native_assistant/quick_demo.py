"""
Quick Demo - Test JARVIS without full setup
Simulates wake word detection and shows UI
"""

import time
import sys
from pathlib import Path

print("="*60)
print("  🤖 JARVIS Native Assistant - Quick Demo")
print("="*60)
print()

# Test 1: UI Demo
print("TEST 1: UI Animation")
print("-" * 60)

try:
    from native_ui import SiriLikeOverlay
    
    print("Creating JARVIS UI overlay...")
    ui = SiriLikeOverlay()
    
    print("\n✅ UI created successfully!")
    print("\n🎬 Starting animation demo...")
    print("   Watch your screen for Siri-like waves!\n")
    
    # Simulate wake word → listen → think → speak cycle
    states = [
        ("listening", "🎤 Listening for your command", 3),
        ("thinking", "🧠 Processing with AI", 2),
        ("speaking", "🗣️ Speaking response", 2)
    ]
    
    ui.show("listening")
    
    for state, description, duration in states:
        print(f"   {description}...")
        ui.update_state(state)
        time.sleep(duration)
    
    print("\n   Done!")
    time.sleep(1)
    ui.hide()
    ui.destroy()
    
    print("\n✅ UI test complete!\n")
    
except Exception as e:
    print(f"\n❌ UI test failed: {e}\n")
    import traceback
    traceback.print_exc()

# Test 2: Component Check
print("\nTEST 2: Component Availability")
print("-" * 60)

components = {
    "Wake Word Engine": "wake_word_engine",
    "Native UI": "native_ui",
    "Voice Processor": "voice_processor",
    "Service Integration": "service_integration"
}

for name, module_name in components.items():
    try:
        __import__(module_name)
        print(f"✅ {name}")
    except Exception as e:
        print(f"❌ {name}: {e}")

print("\n" + "="*60)
print("  Demo Complete!")
print("="*60)
print()
print("📋 To run full JARVIS:")
print()
print("   1. Install dependencies:")
print("      pip install -r requirements.txt")
print()
print("   2. Set up .env with GEMINI_API_KEY")
print()
print("   3. Run:")
print("      python jarvis_main.py")
print()
print("   4. Say 'Hey Jarvis' to activate!")
print()
print("="*60)
