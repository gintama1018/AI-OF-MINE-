"""
Configuration Management for JARVIS
Handles loading and validation of configuration from multiple sources
"""

import os
import yaml
import json
from typing import Any, Dict, Optional
from pathlib import Path
from pydantic import BaseModel, Field, validator
from pydantic_settings import BaseSettings


class AIConfig(BaseModel):
    """AI/ML Configuration"""
    llm_provider: str = "openai"
    llm_model: str = "gpt-4-turbo-preview"
    temperature: float = Field(0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(2000, gt=0)
    
    stt_provider: str = "whisper"
    stt_model: str = "base"
    stt_language: str = "en"
    
    tts_provider: str = "elevenlabs"
    tts_voice_id: str = "default"


class DatabaseConfig(BaseModel):
    """Database Configuration"""
    url: str = "postgresql://jarvis:password@localhost:5432/jarvis"
    pool_size: int = 20
    max_overflow: int = 10


class RedisConfig(BaseModel):
    """Redis Configuration"""
    url: str = "redis://localhost:6379/0"
    queue_db: int = 1
    cache_db: int = 2


class SecurityConfig(BaseModel):
    """Security Configuration"""
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_expiration: int = 3600
    encryption_key: str
    
    @validator("jwt_secret", "encryption_key")
    def validate_secrets(cls, v):
        if not v or v.startswith("your-"):
            raise ValueError("Secret keys must be configured with real values")
        return v


class VectorDBConfig(BaseModel):
    """Vector Database Configuration"""
    provider: str = Field("qdrant", pattern="^(pinecone|weaviate|qdrant)$")
    url: Optional[str] = "http://localhost:6333"
    api_key: Optional[str] = None


class PluginConfig(BaseModel):
    """Plugin System Configuration"""
    sandbox_enabled: bool = True
    timeout: int = 30000
    max_memory: str = "512m"
    max_cpu: float = Field(0.5, ge=0.1, le=1.0)


class FeaturesConfig(BaseModel):
    """Feature Flags"""
    voice_activation: bool = True
    local_mode: bool = False
    offline_fallback: bool = True
    telemetry: bool = True
    analytics: bool = False


class VoiceConfig(BaseModel):
    """Voice Control Configuration"""
    wake_word: str = "jarvis"
    wake_word_sensitivity: float = Field(0.7, ge=0.0, le=1.0)
    hotkey: str = "Ctrl+Shift+J"
    push_to_talk: bool = False


class PerformanceConfig(BaseModel):
    """Performance Configuration"""
    stt_mode: str = Field("hybrid", pattern="^(local|cloud|hybrid)$")
    tts_mode: str = Field("cloud", pattern="^(local|cloud)$")
    response_cache_enabled: bool = True
    response_cache_ttl: int = 86400


class LoggingConfig(BaseModel):
    """Logging Configuration"""
    level: str = Field("info", pattern="^(debug|info|warn|error)$")
    format: str = Field("json", pattern="^(json|text)$")
    sentry_dsn: Optional[str] = None


class AppConfig(BaseModel):
    """Main Application Configuration"""
    name: str = "JARVIS"
    version: str = "0.1.0"
    environment: str = Field("development", pattern="^(development|staging|production)$")
    port: int = Field(3000, gt=0, lt=65536)
    api_port: int = Field(8000, gt=0, lt=65536)


class JarvisConfig(BaseSettings):
    """Complete JARVIS Configuration"""
    app: AppConfig = Field(default_factory=AppConfig)
    ai: AIConfig = Field(default_factory=AIConfig)
    database: DatabaseConfig = Field(default_factory=DatabaseConfig)
    redis: RedisConfig = Field(default_factory=RedisConfig)
    security: SecurityConfig
    vector_db: VectorDBConfig = Field(default_factory=VectorDBConfig)
    plugins: PluginConfig = Field(default_factory=PluginConfig)
    features: FeaturesConfig = Field(default_factory=FeaturesConfig)
    voice: VoiceConfig = Field(default_factory=VoiceConfig)
    performance: PerformanceConfig = Field(default_factory=PerformanceConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        env_nested_delimiter = "__"
        case_sensitive = False


class ConfigManager:
    """Configuration Manager with multiple sources"""
    
    def __init__(self, config_dir: Optional[Path] = None):
        self.config_dir = config_dir or Path.cwd() / "config"
        self.config: Optional[JarvisConfig] = None
    
    def load_config(
        self,
        config_file: str = "default.yaml",
        env_override: bool = True
    ) -> JarvisConfig:
        """Load configuration from file and environment"""
        
        # Load from YAML file
        config_path = self.config_dir / config_file
        config_dict = {}
        
        if config_path.exists():
            with open(config_path, "r") as f:
                config_dict = yaml.safe_load(f) or {}
        
        # Merge with environment variables
        if env_override:
            config_dict = self._merge_env_vars(config_dict)
        
        # Parse and validate
        self.config = JarvisConfig(**config_dict)
        return self.config
    
    def _merge_env_vars(self, config_dict: Dict[str, Any]) -> Dict[str, Any]:
        """Merge environment variables into config"""
        
        # Map environment variables to config structure
        env_mapping = {
            "OPENAI_API_KEY": "ai.llm_api_key",
            "OPENAI_MODEL": "ai.llm_model",
            "DATABASE_URL": "database.url",
            "REDIS_URL": "redis.url",
            "JWT_SECRET": "security.jwt_secret",
            "ENCRYPTION_KEY": "security.encryption_key",
        }
        
        for env_var, config_path in env_mapping.items():
            value = os.getenv(env_var)
            if value:
                self._set_nested(config_dict, config_path, value)
        
        return config_dict
    
    def _set_nested(self, d: Dict, path: str, value: Any):
        """Set nested dictionary value from dot notation path"""
        keys = path.split(".")
        for key in keys[:-1]:
            d = d.setdefault(key, {})
        d[keys[-1]] = value
    
    def save_config(self, config_file: str = "custom.yaml"):
        """Save current configuration to file"""
        if not self.config:
            raise ValueError("No configuration loaded")
        
        config_path = self.config_dir / config_file
        config_dict = self.config.model_dump()
        
        with open(config_path, "w") as f:
            yaml.dump(config_dict, f, default_flow_style=False)
    
    def get(self, path: str, default: Any = None) -> Any:
        """Get configuration value by dot notation path"""
        if not self.config:
            raise ValueError("No configuration loaded")
        
        keys = path.split(".")
        value = self.config.model_dump()
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    def validate(self) -> bool:
        """Validate current configuration"""
        if not self.config:
            return False
        
        try:
            # Pydantic validation happens on load
            # Additional custom validation can go here
            return True
        except Exception as e:
            print(f"Configuration validation failed: {e}")
            return False


# ============================================================================
# Example Usage
# ============================================================================

def example_usage():
    """Example of configuration management"""
    
    config_manager = ConfigManager()
    
    # Load configuration
    try:
        config = config_manager.load_config("default.yaml")
        print(f"✅ Configuration loaded successfully")
        print(f"Environment: {config.app.environment}")
        print(f"LLM Model: {config.ai.llm_model}")
        print(f"Wake Word: {config.voice.wake_word}")
        
        # Access specific values
        stt_mode = config_manager.get("performance.stt_mode")
        print(f"STT Mode: {stt_mode}")
        
        # Validate
        if config_manager.validate():
            print("✅ Configuration is valid")
        
    except Exception as e:
        print(f"❌ Error loading configuration: {e}")


if __name__ == "__main__":
    example_usage()
