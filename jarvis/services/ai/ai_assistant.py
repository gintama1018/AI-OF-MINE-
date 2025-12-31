"""
🤖 AI Assistant Service
Summarize articles, translate text, analyze sentiment using free APIs.
"""

import logging
import requests
from typing import Optional, Dict
import json

logger = logging.getLogger(__name__)


class AIAssistant:
    """AI-powered assistant features."""
    
    def __init__(self):
        """Initialize AI assistant."""
        logger.info("🤖 Initializing AI Assistant...")
        logger.info("✅ AI Assistant initialized")
    
    def summarize_text(self, text: str, max_sentences: int = 3) -> str:
        """
        Summarize text (simple extractive summarization).
        
        Args:
            text: Text to summarize
            max_sentences: Number of sentences in summary
            
        Returns:
            Summary text
        """
        try:
            logger.info(f"📝 Summarizing text ({len(text)} chars)...")
            
            # Simple sentence extraction (first N sentences)
            sentences = text.replace('!', '.').replace('?', '.').split('.')
            sentences = [s.strip() for s in sentences if s.strip()]
            
            summary = '. '.join(sentences[:max_sentences]) + '.'
            
            logger.info(f"✅ Summary created ({len(summary)} chars)")
            return summary
            
        except Exception as e:
            logger.error(f"Failed to summarize: {e}")
            return text[:200] + "..."
    
    def translate_text(self, text: str, target_lang: str = 'es') -> Optional[str]:
        """
        Translate text using free API.
        
        Args:
            text: Text to translate
            target_lang: Target language code (es, fr, de, etc.)
            
        Returns:
            Translated text
        """
        try:
            logger.info(f"🌐 Translating to {target_lang}...")
            
            # Using Google Translate (unofficial)
            url = "https://translate.googleapis.com/translate_a/single"
            params = {
                'client': 'gtx',
                'sl': 'auto',
                'tl': target_lang,
                'dt': 't',
                'q': text
            }
            
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                result = response.json()
                translated = ''.join([item[0] for item in result[0] if item[0]])
                logger.info(f"✅ Translated successfully")
                return translated
            
            return None
            
        except Exception as e:
            logger.error(f"Translation failed: {e}")
            return None
    
    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """
        Analyze sentiment of text (simple keyword-based).
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary with positive, negative, neutral scores
        """
        try:
            logger.info("😊 Analyzing sentiment...")
            
            # Simple keyword-based sentiment
            positive_words = ['good', 'great', 'awesome', 'excellent', 'happy', 'love', 'wonderful', 'amazing']
            negative_words = ['bad', 'terrible', 'awful', 'hate', 'sad', 'horrible', 'worst', 'angry']
            
            text_lower = text.lower()
            words = text_lower.split()
            
            positive_count = sum(1 for word in words if word in positive_words)
            negative_count = sum(1 for word in words if word in negative_words)
            total = len(words)
            
            if total == 0:
                return {'positive': 0.0, 'negative': 0.0, 'neutral': 1.0}
            
            positive_score = positive_count / total
            negative_score = negative_count / total
            neutral_score = max(0, 1 - positive_score - negative_score)
            
            sentiment = {
                'positive': round(positive_score, 2),
                'negative': round(negative_score, 2),
                'neutral': round(neutral_score, 2)
            }
            
            logger.info(f"✅ Sentiment: {sentiment}")
            return sentiment
            
        except Exception as e:
            logger.error(f"Sentiment analysis failed: {e}")
            return {'positive': 0.0, 'negative': 0.0, 'neutral': 1.0}
    
    def get_definition(self, word: str) -> Optional[str]:
        """
        Get word definition using free dictionary API.
        
        Args:
            word: Word to define
            
        Returns:
            Definition text
        """
        try:
            logger.info(f"📖 Getting definition for: {word}")
            
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()[0]
                definition = data['meanings'][0]['definitions'][0]['definition']
                logger.info(f"✅ Definition found")
                return definition
            
            return None
            
        except Exception as e:
            logger.error(f"Failed to get definition: {e}")
            return None


# Singleton
_ai_assistant = None

def get_ai_assistant():
    """Get singleton instance."""
    global _ai_assistant
    if _ai_assistant is None:
        _ai_assistant = AIAssistant()
    return _ai_assistant
