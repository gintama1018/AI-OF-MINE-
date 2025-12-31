"""
🧠 JARVIS LLM Manager
Unified interface for multiple LLM providers (OpenAI, Gemini, Claude, etc.)
"""

import os
from typing import Optional, Dict, Any, List, AsyncIterator
from enum import Enum
from dataclasses import dataclass
import asyncio


class LLMProvider(str, Enum):
    """Supported LLM providers"""
    OPENAI = "openai"
    GEMINI = "gemini"
    CLAUDE = "claude"
    LOCAL = "local"


@dataclass
class LLMConfig:
    """LLM configuration"""
    provider: LLMProvider
    model: str
    api_key: str
    temperature: float = 0.7
    max_tokens: int = 2000
    top_p: float = 1.0
    frequency_penalty: float = 0.0
    presence_penalty: float = 0.0


@dataclass
class Message:
    """Chat message"""
    role: str  # system, user, assistant
    content: str


@dataclass
class LLMResponse:
    """LLM response"""
    content: str
    model: str
    provider: str
    tokens_used: int
    finish_reason: str
    metadata: Dict[str, Any] = None


class LLMManager:
    """Unified LLM manager supporting multiple providers"""
    
    def __init__(self, config: Optional[LLMConfig] = None):
        """Initialize LLM manager"""
        if config is None:
            # Auto-detect from environment
            config = self._load_from_env()
        
        self.config = config
        self._client = None
        self._initialize_client()
    
    def _load_from_env(self) -> LLMConfig:
        """Load configuration from environment variables"""
        provider = os.getenv("AI_PROVIDER", "gemini").lower()
        
        configs = {
            "openai": LLMConfig(
                provider=LLMProvider.OPENAI,
                model=os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview"),
                api_key=os.getenv("OPENAI_API_KEY", ""),
                temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.7")),
                max_tokens=int(os.getenv("OPENAI_MAX_TOKENS", "2000"))
            ),
            "gemini": LLMConfig(
                provider=LLMProvider.GEMINI,
                model=os.getenv("GEMINI_MODEL", "gemini-1.5-pro"),
                api_key=os.getenv("GEMINI_API_KEY", ""),
                temperature=float(os.getenv("GEMINI_TEMPERATURE", "0.7")),
                max_tokens=int(os.getenv("GEMINI_MAX_TOKENS", "2000"))
            )
        }
        
        return configs.get(provider, configs["gemini"])
    
    def _initialize_client(self):
        """Initialize the appropriate LLM client"""
        if self.config.provider == LLMProvider.OPENAI:
            self._initialize_openai()
        elif self.config.provider == LLMProvider.GEMINI:
            self._initialize_gemini()
        else:
            raise ValueError(f"Unsupported provider: {self.config.provider}")
    
    def _initialize_openai(self):
        """Initialize OpenAI client"""
        try:
            from openai import AsyncOpenAI
            self._client = AsyncOpenAI(api_key=self.config.api_key)
        except ImportError:
            raise ImportError("OpenAI library not installed. Run: pip install openai")
    
    def _initialize_gemini(self):
        """Initialize Gemini client"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.config.api_key)
            self._client = genai.GenerativeModel(self.config.model)
        except ImportError:
            raise ImportError("Google Generative AI library not installed. Run: pip install google-generativeai")
    
    async def generate(
        self,
        messages: List[Message],
        stream: bool = False,
        **kwargs
    ) -> LLMResponse:
        """Generate response from LLM"""
        
        if self.config.provider == LLMProvider.OPENAI:
            return await self._generate_openai(messages, stream, **kwargs)
        elif self.config.provider == LLMProvider.GEMINI:
            return await self._generate_gemini(messages, stream, **kwargs)
        else:
            raise ValueError(f"Unsupported provider: {self.config.provider}")
    
    async def _generate_openai(
        self,
        messages: List[Message],
        stream: bool = False,
        **kwargs
    ) -> LLMResponse:
        """Generate response using OpenAI"""
        
        formatted_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]
        
        response = await self._client.chat.completions.create(
            model=self.config.model,
            messages=formatted_messages,
            temperature=kwargs.get("temperature", self.config.temperature),
            max_tokens=kwargs.get("max_tokens", self.config.max_tokens),
            stream=stream
        )
        
        if stream:
            return response  # Return stream object
        
        return LLMResponse(
            content=response.choices[0].message.content,
            model=response.model,
            provider="openai",
            tokens_used=response.usage.total_tokens,
            finish_reason=response.choices[0].finish_reason,
            metadata={"usage": response.usage}
        )
    
    async def _generate_gemini(
        self,
        messages: List[Message],
        stream: bool = False,
        **kwargs
    ) -> LLMResponse:
        """Generate response using Gemini"""
        
        # Convert messages to Gemini format
        # System message becomes part of the first user message
        system_prompt = ""
        user_messages = []
        
        for msg in messages:
            if msg.role == "system":
                system_prompt = msg.content
            else:
                user_messages.append(msg)
        
        # Combine system prompt with first user message
        if system_prompt and user_messages:
            first_msg = user_messages[0]
            if first_msg.role == "user":
                first_msg.content = f"{system_prompt}\n\n{first_msg.content}"
        
        # For now, use the last user message (Gemini handles conversation context differently)
        prompt = user_messages[-1].content if user_messages else ""
        
        # Generate response
        response = await asyncio.to_thread(
            self._client.generate_content,
            prompt,
            generation_config={
                "temperature": kwargs.get("temperature", self.config.temperature),
                "max_output_tokens": kwargs.get("max_tokens", self.config.max_tokens),
            },
            stream=stream
        )
        
        if stream:
            return response  # Return stream object
        
        return LLMResponse(
            content=response.text,
            model=self.config.model,
            provider="gemini",
            tokens_used=response.usage_metadata.total_token_count if hasattr(response, 'usage_metadata') else 0,
            finish_reason="stop",
            metadata={
                "candidates": len(response.candidates) if hasattr(response, 'candidates') else 1
            }
        )
    
    async def generate_stream(
        self,
        messages: List[Message],
        **kwargs
    ) -> AsyncIterator[str]:
        """Generate streaming response"""
        
        if self.config.provider == LLMProvider.OPENAI:
            async for chunk in await self._generate_openai(messages, stream=True, **kwargs):
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        
        elif self.config.provider == LLMProvider.GEMINI:
            response = await self._generate_gemini(messages, stream=True, **kwargs)
            for chunk in response:
                yield chunk.text
    
    def complete(self, prompt: str, **kwargs) -> str:
        """Synchronous completion (for simple use cases)"""
        import asyncio
        
        messages = [Message(role="user", content=prompt)]
        loop = asyncio.get_event_loop()
        response = loop.run_until_complete(self.generate(messages, **kwargs))
        return response.content


# Convenience functions
_default_manager: Optional[LLMManager] = None


def get_llm_manager() -> LLMManager:
    """Get or create default LLM manager"""
    global _default_manager
    if _default_manager is None:
        _default_manager = LLMManager()
    return _default_manager


async def ask(prompt: str, **kwargs) -> str:
    """Quick ask function"""
    manager = get_llm_manager()
    messages = [Message(role="user", content=prompt)]
    response = await manager.generate(messages, **kwargs)
    return response.content


async def chat(messages: List[Dict[str, str]], **kwargs) -> str:
    """Quick chat function"""
    manager = get_llm_manager()
    msg_objects = [Message(role=m["role"], content=m["content"]) for m in messages]
    response = await manager.generate(msg_objects, **kwargs)
    return response.content


if __name__ == "__main__":
    """Test the LLM manager"""
    import asyncio
    
    async def test():
        print("🧪 Testing LLM Manager\n")
        
        # Test 1: Simple question
        print("Test 1: Simple Question")
        response = await ask("What is the capital of France?")
        print(f"Response: {response}\n")
        
        # Test 2: Chat with context
        print("Test 2: Chat with Context")
        messages = [
            {"role": "system", "content": "You are JARVIS, Tony Stark's AI assistant."},
            {"role": "user", "content": "Who are you?"}
        ]
        response = await chat(messages)
        print(f"Response: {response}\n")
        
        # Test 3: Streaming
        print("Test 3: Streaming Response")
        manager = get_llm_manager()
        print("Response: ", end="", flush=True)
        async for chunk in manager.generate_stream([Message(role="user", content="Count from 1 to 5")]):
            print(chunk, end="", flush=True)
        print("\n")
    
    asyncio.run(test())
