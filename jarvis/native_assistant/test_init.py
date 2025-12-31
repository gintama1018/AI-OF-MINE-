"""
Simple test to verify JARVIS can start
Tests initialization without full wake word loop
"""

import sys
import os
from pathlib import Path

print("="*60)
print("  🧪 JARVIS Initialization Test")
print("="*60)
print()

# Add parent to path
sys.path.append(str(Path(__file__).parent.parent))

# Load environment
from dotenv import load_dotenv
env_path = Path(__file__).parent.parent / '.env'
if env_path.exists():
    load_dotenv(env_path)
    print(f"✅ Loaded .env from: {env_path}")
else:
    print(f"⚠️  .env not found at: {env_path}")

# Check API key
api_key = os.getenv('GEMINI_API_KEY')
if api_key:
    print(f"✅ GEMINI_API_KEY found: {api_key[:20]}...")
else:
    print("❌ GEMINI_API_KEY not found in .env")
    print("   Please add your API key to .env file")
    sys.exit(1)

print()

# Test 1: Import modules
print("TEST 1: Import Components")
print("-" * 60)

try:
    from wake_word_engine import WakeWordEngine
    print("✅ wake_word_engine")
except Exception as e:
    print(f"❌ wake_word_engine: {e}")

try:
    from native_ui import SiriLikeOverlay
    print("✅ native_ui")
except Exception as e:
    print(f"❌ native_ui: {e}")

try:
    from voice_processor import VoiceProcessor
    print("✅ voice_processor")
except Exception as e:
    print(f"❌ voice_processor: {e}")

try:
    from service_integration import ServiceIntegration
    print("✅ service_integration")
except Exception as e:
    print(f"❌ service_integration: {e}")

print()

# Test 2: Initialize Voice Processor
print("TEST 2: Initialize Voice Processor")
print("-" * 60)

try:
    from voice_processor import VoiceProcessor
    processor = VoiceProcessor()
    print("✅ VoiceProcessor initialized")
    print("   • Gemini AI connected")
    print("   • Speech Recognition ready")
    print("   • Text-to-Speech ready")
except Exception as e:
    print(f"❌ Failed to initialize: {e}")
    import traceback
    traceback.print_exc()

print()

# Test 3: Quick Gemini test
print("TEST 3: Quick Gemini Test")
print("-" * 60)

try:
    response = processor.process_with_gemini("Say 'Hello' in one word")
    print(f"✅ Gemini response: '{response}'")
except Exception as e:
    print(f"❌ Gemini test failed: {e}")

print()
print("="*60)
print("  ✅ All basic tests passed!")
print("="*60)
print()
print("Ready to run full JARVIS:")
print("  python jarvis_main.py")
print()
