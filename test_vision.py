"""
🧪 Test Vision Capabilities
"""
import sys
import os
import logging
from pathlib import Path
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.getcwd())

# Load env
load_dotenv('jarvis/.env')

from jarvis.services.vision.vision_engine import VisionEngine
from jarvis.services.input.screen_analyzer import ScreenAnalyzer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_vision():
    print("👁️ Testing Vision Engine...")
    
    # 1. Initialize
    analyzer = ScreenAnalyzer()
    vision = VisionEngine()
    
    if not vision.client:
        print("❌ Vision Engine failed to initialize (Check API Key)")
        return

    # 2. Capture Screen
    print("📸 Capturing screen...")
    image = analyzer.capture_screen_image()
    
    if not image:
        print("❌ Failed to capture screen")
        return
        
    print(f"✅ Screen captured: {image.size}")
    
    # 3. Analyze
    print("🧠 Sending to Gemini 2.0 Flash...")
    prompt = "Describe what you see on this screen in one sentence."
    
    result = vision.analyze_image(image, prompt)
    
    print("\n" + "="*50)
    print(f"🤖 JARVIS SEES: {result}")
    print("="*50 + "\n")

if __name__ == "__main__":
    test_vision()
