#!/usr/bin/env python3
"""
🔍 List Available Gemini Models
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

api_key = os.getenv('GEMINI_API_KEY')
print(f"🔑 API Key: {api_key[:10]}...{api_key[-4:]}")

try:
    import google.generativeai as genai
    
    # Configure
    genai.configure(api_key=api_key)
    
    print("\n📋 Available Gemini Models:")
    print("=" * 60)
    
    # List all models
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"\n✅ {model.name}")
            print(f"   Display Name: {model.display_name}")
            print(f"   Description: {model.description}")
    
    print("\n" + "=" * 60)
    print("\n🎯 Testing with gemini-pro (most common model):")
    print("=" * 60)
    
    # Test with gemini-pro
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content("Say 'Hello! I am JARVIS, ready to assist you!' in a cool way.")
    
    print(f"\n🤖 Response:\n{response.text}")
    
    print("\n✅ SUCCESS! Model 'gemini-pro' works!")
    print("\n📝 Update your .env file with:")
    print("   GEMINI_MODEL=gemini-pro")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
