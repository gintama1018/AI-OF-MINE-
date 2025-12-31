#!/usr/bin/env python3
"""
🔍 Gemini Model Checker
Lists all available Gemini models for your API key
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

def check_available_models():
    """Check which Gemini models are available"""
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║       🔍 GEMINI MODEL CHECKER 🔍                 ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Get API key
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key or api_key == 'your-gemini-api-key-here':
        print("❌ ERROR: GEMINI_API_KEY not set in .env file")
        return
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-4:]}\n")
    
    try:
        import google.generativeai as genai
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        
        print("📋 Fetching available models...\n")
        print("=" * 80)
        
        # List all models
        models = genai.list_models()
        
        generative_models = []
        
        for model in models:
            # Check if model supports generateContent
            if 'generateContent' in model.supported_generation_methods:
                generative_models.append(model)
                print(f"✅ {model.name}")
                print(f"   Display Name: {model.display_name}")
                print(f"   Description: {model.description[:100]}...")
                print(f"   Supported Methods: {', '.join(model.supported_generation_methods)}")
                print(f"   Input Token Limit: {model.input_token_limit:,}")
                print(f"   Output Token Limit: {model.output_token_limit:,}")
                print()
        
        print("=" * 80)
        print(f"\n📊 Found {len(generative_models)} models that support text generation\n")
        
        # Recommend best models
        print("🎯 RECOMMENDED MODELS FOR JARVIS:\n")
        
        recommendations = {
            "models/gemini-1.5-flash": "⚡ FASTEST - Best for quick responses, real-time chat",
            "models/gemini-1.5-flash-8b": "💨 ULTRA-FAST - Smaller, faster, good for simple tasks",
            "models/gemini-1.5-pro": "🧠 SMARTEST - Best reasoning, complex tasks (if available)",
            "models/gemini-2.0-flash-exp": "🚀 LATEST - Experimental, cutting edge features",
            "models/gemini-exp-1206": "🔬 EXPERIMENTAL - Latest experimental model"
        }
        
        for model in generative_models:
            if model.name in recommendations:
                print(f"  {model.name}")
                print(f"  {recommendations[model.name]}")
                print()
        
        # Test the best available model
        print("=" * 80)
        print("\n🧪 TESTING BEST AVAILABLE MODEL\n")
        
        # Try models in order of preference
        test_models = [
            "gemini-2.0-flash-exp",
            "gemini-1.5-flash",
            "gemini-1.5-flash-8b",
            "gemini-1.5-pro"
        ]
        
        best_model = None
        for test_name in test_models:
            for model in generative_models:
                if test_name in model.name:
                    best_model = model.name
                    break
            if best_model:
                break
        
        if best_model:
            print(f"🎯 Testing: {best_model}\n")
            
            model = genai.GenerativeModel(best_model)
            response = model.generate_content("Say hello and introduce yourself as JARVIS in one sentence.")
            
            print(f"✅ TEST SUCCESSFUL!")
            print(f"\n🤖 Response from {best_model}:")
            print(f"   {response.text}\n")
            
            print("=" * 80)
            print(f"\n💡 RECOMMENDATION: Use '{best_model}' for JARVIS\n")
            print(f"📝 Update your .env file:")
            print(f"   GEMINI_MODEL={best_model}\n")
            
            return best_model
        else:
            print("⚠️  No suitable model found")
            return None
    
    except ImportError:
        print("❌ google-generativeai not installed")
        print("   Run: pip install google-generativeai")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    best_model = check_available_models()
    
    if best_model:
        print("""
    ╔══════════════════════════════════════════════════╗
    ║              ✅ NEXT STEPS ✅                    ║
    ╠══════════════════════════════════════════════════╣
    ║  1. Update .env with recommended model name      ║
    ║  2. Run: python test_gemini.py                   ║
    ║  3. Enjoy JARVIS! 🚀                             ║
    ╚══════════════════════════════════════════════════╝
        """)
