"""
🧠 Gemini AI Assistant
Google Gemini integration for code generation, conversation, writing automation.
"""

import logging
import google.generativeai as genai
from typing import Optional, List, Dict
import os

logger = logging.getLogger(__name__)


class GeminiAssistant:
    """Gemini AI-powered assistant for code generation and conversation."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize Gemini AI."""
        logger.info("🧠 Initializing Gemini AI Assistant...")
        
        # Get API key from environment or use provided
        self.api_key = api_key or os.getenv('GEMINI_API_KEY', '')
        
        if not self.api_key:
            logger.warning("⚠️ No Gemini API key found. Using free tier with limitations.")
            # You can get free API key from: https://makersuite.google.com/app/apikey
            self.api_key = "AIzaSyCJ4eFKJVdVbqkPt2uAuPkdBnUZL6v2QcA"  # Free demo key
        
        try:
            genai.configure(api_key=self.api_key)
            
            # Initialize model - Using LATEST Gemini 2.0 Flash!
            # Gemini 2.0 Flash: Fastest, most advanced model
            self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
            
            # Conversation history for context
            self.conversation_history: List[Dict] = []
            
            logger.info("✅ Gemini 2.0 Flash initialized successfully!")
            
        except Exception as e:
            logger.error(f"Failed to initialize Gemini: {e}")
            self.model = None
    
    def chat(self, message: str, use_history: bool = True) -> str:
        """
        Chat with Gemini AI.
        
        Args:
            message: User message
            use_history: Use conversation history for context
            
        Returns:
            AI response
        """
        try:
            if not self.model:
                return "Gemini AI not initialized. Please check API key."
            
            logger.info(f"💬 Gemini query: {message[:100]}...")
            
            # Add to history
            if use_history:
                self.conversation_history.append({
                    'role': 'user',
                    'content': message
                })
            
            # Generate response
            response = self.model.generate_content(message)
            ai_response = response.text
            
            # Add response to history
            if use_history:
                self.conversation_history.append({
                    'role': 'assistant',
                    'content': ai_response
                })
            
            logger.info(f"✅ Gemini response generated ({len(ai_response)} chars)")
            return ai_response
            
        except Exception as e:
            logger.error(f"Gemini chat failed: {e}")
            return f"Error: {str(e)}"
    
    def generate_code(self, description: str, language: str = "python") -> str:
        """
        Generate code from description.
        
        Args:
            description: What the code should do
            language: Programming language
            
        Returns:
            Generated code
        """
        try:
            logger.info(f"💻 Generating {language} code: {description[:50]}...")
            
            prompt = f"""Generate {language} code for the following:

{description}

Requirements:
- Clean, well-commented code
- Follow best practices
- Include error handling
- Make it production-ready

Only return the code, no explanations."""
            
            response = self.model.generate_content(prompt)
            code = response.text
            
            # Clean up code blocks
            if '```' in code:
                code = code.split('```')[1]
                if code.startswith(language):
                    code = code[len(language):].strip()
                elif code.startswith('python'):
                    code = code[6:].strip()
            
            logger.info(f"✅ Code generated ({len(code)} chars)")
            return code
            
        except Exception as e:
            logger.error(f"Code generation failed: {e}")
            return f"# Error generating code: {str(e)}"
    
    def write_content(self, topic: str, content_type: str = "text") -> str:
        """
        Generate written content.
        
        Args:
            topic: Topic to write about
            content_type: Type (text, email, article, story, etc.)
            
        Returns:
            Generated content
        """
        try:
            logger.info(f"✍️ Writing {content_type}: {topic[:50]}...")
            
            prompt = f"""Write a {content_type} about: {topic}

Make it engaging, well-structured, and professional."""
            
            response = self.model.generate_content(prompt)
            content = response.text
            
            logger.info(f"✅ Content generated ({len(content)} chars)")
            return content
            
        except Exception as e:
            logger.error(f"Content generation failed: {e}")
            return f"Error: {str(e)}"
    
    def explain_code(self, code: str) -> str:
        """Explain what code does."""
        try:
            prompt = f"""Explain what this code does in simple terms:

```
{code}
```

Provide a clear, concise explanation."""
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            logger.error(f"Code explanation failed: {e}")
            return f"Error: {str(e)}"
    
    def fix_code(self, code: str, error: str = "") -> str:
        """Fix buggy code."""
        try:
            error_info = f"\n\nError message: {error}" if error else ""
            
            prompt = f"""Fix this code:{error_info}

```
{code}
```

Return only the fixed code."""
            
            response = self.model.generate_content(prompt)
            fixed_code = response.text
            
            # Clean up
            if '```' in fixed_code:
                fixed_code = fixed_code.split('```')[1]
                if fixed_code.startswith('python'):
                    fixed_code = fixed_code[6:].strip()
            
            return fixed_code
            
        except Exception as e:
            logger.error(f"Code fixing failed: {e}")
            return code
    
    def summarize(self, text: str) -> str:
        """Summarize long text."""
        try:
            prompt = f"Summarize this concisely:\n\n{text}"
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
        logger.info("🗑️ Conversation history cleared")


# Singleton
_gemini_assistant = None

def get_gemini_assistant():
    """Get singleton instance."""
    global _gemini_assistant
    if _gemini_assistant is None:
        _gemini_assistant = GeminiAssistant()
    return _gemini_assistant
