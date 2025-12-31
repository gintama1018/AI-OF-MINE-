#!/usr/bin/env python3
"""
✅ Gemini API Correct Test
Testing with proper model names
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

api_key = os.getenv('GEMINI_API_KEY')

try:
    import google.generativeai as genai
    
    # Configure
    genai.configure(api_key=api_key)
    
    print("🚀 Testing Gemini Models")
    print("=" * 70)
    
    # Test different models
    models_to_test = [
        "models/gemini-2.5-flash",           # Fastest & Latest stable
        "models/gemini-2.5-pro",             # Most powerful stable
        "models/gemini-2.0-flash",           # Fast alternative
    ]
    
    for model_name in models_to_test:
        print(f"\n🧪 Testing: {model_name}")
        print("-" * 70)
        
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(
                "Say 'Hello! I am JARVIS, your AI assistant. Ready to serve you!' in a cool way."
            )
            
            print(f"✅ SUCCESS!")
            print(f"🤖 Response:\n{response.text}\n")
            print(f"📊 Model Info:")
            print(f"   - Usage Metadata: {response.usage_metadata}")
            
            # If first test succeeds, recommend this model
            print(f"\n🎯 RECOMMENDED MODEL: {model_name}")
            print(f"📝 Update .env with:")
            print(f"   GEMINI_MODEL={model_name}")
            break
            
        except Exception as e:
            print(f"❌ Failed: {e}\n")
            continue
    
    print("\n" + "=" * 70)
    print("✅ GEMINI API TESTING COMPLETE!")
    print("=" * 70)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
