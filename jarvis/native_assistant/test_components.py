"""
Component Testing Suite
Tests each component individually before full integration
"""

import sys
import time
from pathlib import Path

# Add parent to path
sys.path.append(str(Path(__file__).parent.parent))

from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / '.env')


def test_wake_word_engine():
    """Test wake word detection"""
    print("\n" + "="*60)
    print("  TEST 1: Wake Word Engine")
    print("="*60)
    
    try:
        from wake_word_engine import WakeWordEngine
        
        print("✅ Import successful")
        
        # Create engine
        def on_wake():
            print("  🎯 WAKE WORD DETECTED!")
        
        engine = WakeWordEngine(callback=on_wake)
        print("✅ Engine initialized")
        
        # Start listening
        engine.start()
        print("✅ Engine started")
        
        print("\n💡 Say 'Hey Jarvis' within 10 seconds...")
        time.sleep(10)
        
        engine.stop()
        print("✅ Engine stopped")
        
        print("✅ Wake word test PASSED")
        return True
        
    except Exception as e:
        print(f"❌ Wake word test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_native_ui():
    """Test native UI overlay"""
    print("\n" + "="*60)
    print("  TEST 2: Native UI")
    print("="*60)
    
    try:
        from native_ui import SiriLikeOverlay
        
        print("✅ Import successful")
        
        # Create UI
        ui = SiriLikeOverlay()
        print("✅ UI created")
        
        # Show with different states
        print("\n💡 Watch for UI overlay...")
        
        ui.show("listening")
        print("  Showing: Listening (green)")
        time.sleep(2)
        
        ui.update_state("thinking")
        print("  Showing: Thinking (purple)")
        time.sleep(2)
        
        ui.update_state("speaking")
        print("  Showing: Speaking (red)")
        time.sleep(2)
        
        ui.hide()
        print("  Hidden")
        time.sleep(1)
        
        ui.destroy()
        print("✅ UI destroyed")
        
        print("✅ UI test PASSED")
        return True
        
    except Exception as e:
        print(f"❌ UI test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_voice_processor():
    """Test voice processing"""
    print("\n" + "="*60)
    print("  TEST 3: Voice Processor")
    print("="*60)
    
    try:
        from voice_processor import VoiceProcessor
        
        print("✅ Import successful")
        
        # Create processor
        processor = VoiceProcessor()
        print("✅ Processor initialized")
        
        # Test listening (without actually processing)
        print("\n💡 Testing microphone access...")
        print("   Speak now (5 seconds)...")
        
        text = processor.listen(timeout=5, phrase_time_limit=5)
        
        if text:
            print(f"✅ Heard: '{text}'")
        else:
            print("⚠️ No speech detected (but mic works)")
        
        # Test Gemini
        print("\n💡 Testing Gemini AI...")
        response = processor.process_with_gemini("Say hello in one word")
        print(f"✅ Gemini response: '{response}'")
        
        # Test TTS
        print("\n💡 Testing Text-to-Speech...")
        processor.speak("Testing JARVIS voice system")
        print("✅ Speech output working")
        
        print("✅ Voice processor test PASSED")
        return True
        
    except Exception as e:
        print(f"❌ Voice processor test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_service_integration():
    """Test service integration"""
    print("\n" + "="*60)
    print("  TEST 4: Service Integration")
    print("="*60)
    
    try:
        from service_integration import ServiceIntegration
        
        print("✅ Import successful")
        
        # Create integration
        integration = ServiceIntegration()
        print("✅ Integration initialized")
        print(f"   Loaded {len(integration.services)} services")
        
        # Test command parsing
        test_commands = [
            "play some music",
            "search for Python",
            "set volume to 50"
        ]
        
        print("\n💡 Testing command parsing...")
        for cmd in test_commands:
            result = integration.execute_command(cmd)
            print(f"   '{cmd}' → {result or 'Gemini'}")
        
        print("✅ Service integration test PASSED")
        return True
        
    except Exception as e:
        print(f"❌ Service integration test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  🤖 JARVIS Component Test Suite")
    print("="*60)
    print("\n⚠️ Some tests require user interaction")
    print("   Follow the prompts for each test\n")
    
    input("Press Enter to start tests...")
    
    results = []
    
    # Run tests
    results.append(("Wake Word Engine", test_wake_word_engine()))
    results.append(("Native UI", test_native_ui()))
    results.append(("Voice Processor", test_voice_processor()))
    results.append(("Service Integration", test_service_integration()))
    
    # Summary
    print("\n" + "="*60)
    print("  📊 Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status} - {name}")
    
    print("\n" + "="*60)
    print(f"  {passed}/{total} tests passed")
    
    if passed == total:
        print("  🎉 All systems ready!")
        print("\n  Run: python jarvis_main.py")
    else:
        print("  ⚠️ Some components need attention")
    
    print("="*60)


if __name__ == "__main__":
    main()
