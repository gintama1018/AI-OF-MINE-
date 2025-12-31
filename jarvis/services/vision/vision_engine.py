"""
👁️ Vision Engine
Uses Gemini 2.0 Flash to analyze screen content
"""

import logging
import io
from PIL import Image
from google import genai
from google.genai import types
import os

logger = logging.getLogger(__name__)

class VisionEngine:
    """
    Handles visual analysis using Gemini Vision capabilities
    """
    
    def __init__(self, api_key=None):
        if not api_key:
            api_key = os.getenv('GEMINI_API_KEY')
            
        if not api_key:
            logger.warning("⚠️ VisionEngine: No API key found")
            self.client = None
        else:
            self.client = genai.Client(api_key=api_key)
            self.model_id = "gemini-2.0-flash-exp"
            logger.info("👁️ Vision Engine initialized")

    def analyze_image(self, image: Image.Image, prompt: str = "Describe this image") -> str:
        """
        Analyze an image using Gemini
        
        Args:
            image: PIL Image object
            prompt: Question or instruction about the image
            
        Returns:
            str: AI analysis result
        """
        if not self.client:
            return "Vision capabilities are not available (Check API Key)."

        try:
            logger.info(f"👁️ Analyzing image with prompt: '{prompt}'...")
            
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=[prompt, image]
            )
            
            result = response.text.strip()
            logger.info("✅ Analysis complete")
            return result
            
        except Exception as e:
            logger.error(f"❌ Vision analysis failed: {e}")
            return f"I couldn't analyze the screen. Error: {str(e)}"
