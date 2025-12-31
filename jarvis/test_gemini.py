#!/usr/bin/env python3
"""
🧪 JARVIS Gemini API Test Script
Tests Google Gemini API integration
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

def test_gemini():
    """Test Gemini API with various prompts"""
    
    print("🚀 JARVIS Gemini API Test")
    print("=" * 50)
    
    # Get API key
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key or api_key == 'your-gemini-api-key-here':
        print("❌ ERROR: GEMINI_API_KEY not set in .env file")
        print("\n📝 Please add your Gemini API key to .env:")
        print("   GEMINI_API_KEY=your-actual-key-here")
        return False
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-4:]}")
    
    try:
        # Import Google Generative AI
        try:
            import google.generativeai as genai
            print("✅ google-generativeai library imported")
        except ImportError:
            print("❌ google-generativeai not installed")
            print("\n📦 Installing google-generativeai...")
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "google-generativeai", "-q"])
            import google.generativeai as genai
            print("✅ google-generativeai installed successfully")
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        print(f"✅ Gemini configured")
        
        # Get model
        model_name = os.getenv('GEMINI_MODEL', 'gemini-1.5-pro')
        print(f"📡 Using model: {model_name}")
        
        model = genai.GenerativeModel(model_name)
        print(f"✅ Model loaded: {model_name}")
        
        # Test 1: Simple greeting
        print("\n" + "=" * 50)
        print("🧪 TEST 1: Simple Greeting")
        print("=" * 50)
        response = model.generate_content("Hello! Please introduce yourself briefly.")
        print(f"🤖 Response:\n{response.text}")
        
        # Test 2: JARVIS personality
        print("\n" + "=" * 50)
        print("🧪 TEST 2: JARVIS Personality")
        print("=" * 50)
        prompt = """You are JARVIS, an advanced AI assistant inspired by Iron Man's AI. 
Respond to this question in JARVIS's characteristic style:
'What can you help me with today?'"""
        response = model.generate_content(prompt)
        print(f"🤖 JARVIS Response:\n{response.text}")
        
        # Test 3: Code generation
        print("\n" + "=" * 50)
        print("🧪 TEST 3: Code Generation")
        print("=" * 50)
        code_prompt = "Write a Python function to calculate Fibonacci numbers recursively. Keep it simple."
        response = model.generate_content(code_prompt)
        print(f"🤖 Code Response:\n{response.text}")
        
        # Test 4: Reasoning
        print("\n" + "=" * 50)
        print("🧪 TEST 4: Reasoning & Analysis")
        print("=" * 50)
        reasoning_prompt = "Explain the difference between AI, Machine Learning, and Deep Learning in simple terms."
        response = model.generate_content(reasoning_prompt)
        print(f"🤖 Explanation:\n{response.text}")
        
        # Test 5: Model info
        print("\n" + "=" * 50)
        print("📊 MODEL INFORMATION")
        print("=" * 50)
        print(f"Model: {model_name}")
        print(f"Temperature: {os.getenv('GEMINI_TEMPERATURE', '0.7')}")
        print(f"Max Tokens: {os.getenv('GEMINI_MAX_TOKENS', '2000')}")
        
        print("\n" + "=" * 50)
        print("✅ ALL TESTS PASSED!")
        print("=" * 50)
        print("\n🎉 Gemini API is working perfectly!")
        print("🚀 You're ready to integrate Gemini into JARVIS!")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print(f"\n🔍 Error Type: {type(e).__name__}")
        import traceback
        print("\n📋 Full Traceback:")
        traceback.print_exc()
        return False

def test_streaming():
    """Test Gemini streaming responses"""
    
    print("\n" + "=" * 50)
    print("🧪 BONUS TEST: Streaming Response")
    print("=" * 50)
    
    try:
        import google.generativeai as genai
        
        api_key = os.getenv('GEMINI_API_KEY')
        genai.configure(api_key=api_key)
        
        model_name = os.getenv('GEMINI_MODEL', 'gemini-1.5-pro')
        model = genai.GenerativeModel(model_name)
        
        print("🎬 Generating streaming response...")
        print("🤖 JARVIS: ", end='', flush=True)
        
        response = model.generate_content(
            "Tell me a very short joke about AI assistants.",
            stream=True
        )
        
        for chunk in response:
            print(chunk.text, end='', flush=True)
        
        print("\n\n✅ Streaming test successful!")
        
    except Exception as e:
        print(f"\n⚠️ Streaming test failed: {str(e)}")

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║         🤖 JARVIS GEMINI API TESTER 🤖          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    success = test_gemini()
    
    if success:
        test_streaming()
        
        print("""
    ╔══════════════════════════════════════════════════╗
    ║              🎊 NEXT STEPS 🎊                    ║
    ╠══════════════════════════════════════════════════╣
    ║  1. Gemini is now configured as AI_PROVIDER      ║
    ║  2. You can start building JARVIS features       ║
    ║  3. Try creating a plugin with Gemini support    ║
    ║  4. Start the desktop app: cd apps\\desktop       ║
    ║     npm install && npm run dev                   ║
    ╚══════════════════════════════════════════════════╝
        """)
    else:
        print("""
    ╔══════════════════════════════════════════════════╗
    ║              ⚠️  TROUBLESHOOTING ⚠️              ║
    ╠══════════════════════════════════════════════════╣
    ║  1. Check your API key in .env file              ║
    ║  2. Get API key from:                            ║
    ║     https://makersuite.google.com/app/apikey     ║
    ║  3. Make sure you have internet connection       ║
    ║  4. Verify API key has proper permissions        ║
    ╚══════════════════════════════════════════════════╝
        """)
