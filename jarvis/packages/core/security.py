"""
Security Framework for JARVIS
JWT authentication, permissions, and encryption utilities
"""

import os
import jwt
import hashlib
import secrets
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
from pydantic import BaseModel


# ============================================================================
# JWT Authentication
# ============================================================================

class TokenPayload(BaseModel):
    """JWT token payload"""
    sub: str  # user_id
    scopes: List[str]
    session_id: str
    device_id: str
    exp: datetime
    iat: datetime


class JWTManager:
    """JWT token management"""
    
    def __init__(
        self,
        secret_key: Optional[str] = None,
        algorithm: str = "HS256",
        expiration: int = 3600
    ):
        self.secret_key = secret_key or os.getenv("JWT_SECRET", secrets.token_hex(32))
        self.algorithm = algorithm
        self.expiration = expiration
    
    def create_token(
        self,
        user_id: str,
        scopes: List[str],
        session_id: str,
        device_id: str
    ) -> str:
        """Create a JWT token"""
        now = datetime.utcnow()
        payload = {
            "sub": user_id,
            "scopes": scopes,
            "session_id": session_id,
            "device_id": device_id,
            "exp": now + timedelta(seconds=self.expiration),
            "iat": now
        }
        
        token = jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
        return token
    
    def verify_token(self, token: str) -> TokenPayload:
        """Verify and decode a JWT token"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return TokenPayload(**payload)
        except jwt.ExpiredSignatureError:
            raise ValueError("Token has expired")
        except jwt.InvalidTokenError as e:
            raise ValueError(f"Invalid token: {e}")
    
    def refresh_token(self, token: str) -> str:
        """Refresh an existing token"""
        payload = self.verify_token(token)
        return self.create_token(
            user_id=payload.sub,
            scopes=payload.scopes,
            session_id=payload.session_id,
            device_id=payload.device_id
        )


# ============================================================================
# Permission Management
# ============================================================================

class PermissionDenied(Exception):
    """Permission denied exception"""
    pass


class PermissionManager:
    """Permission and scope management"""
    
    # Scope hierarchy (child scopes inherit parent permissions)
    SCOPE_HIERARCHY = {
        "admin": ["*"],
        "files.write": ["files.read"],
        "files.delete": ["files.read", "files.write"],
        "calendar.write": ["calendar.read"],
        "email.send": ["email.read"],
        "system.control": ["system.info"],
    }
    
    def __init__(self):
        self.confirmation_handlers: Dict[str, callable] = {}
    
    def has_scope(self, user_scopes: List[str], required_scope: str) -> bool:
        """Check if user has required scope"""
        # Admin has all permissions
        if "admin" in user_scopes or "*" in user_scopes:
            return True
        
        # Direct scope match
        if required_scope in user_scopes:
            return True
        
        # Check scope hierarchy
        for user_scope in user_scopes:
            if user_scope in self.SCOPE_HIERARCHY:
                if required_scope in self.SCOPE_HIERARCHY[user_scope]:
                    return True
        
        return False
    
    def check_permission(
        self,
        user_scopes: List[str],
        required_scopes: List[str],
        action: Optional[str] = None
    ) -> bool:
        """Check if user has all required permissions"""
        for scope in required_scopes:
            if not self.has_scope(user_scopes, scope):
                raise PermissionDenied(
                    f"Missing required scope: {scope} for action: {action or 'unknown'}"
                )
        return True
    
    async def request_user_confirmation(
        self,
        action: str,
        args: Dict[str, Any],
        timeout: int = 30
    ) -> bool:
        """Request user confirmation for sensitive actions"""
        if action in self.confirmation_handlers:
            return await self.confirmation_handlers[action](args, timeout)
        
        # Default: always confirm for safety
        print(f"⚠️  Confirmation required for: {action}")
        print(f"   Args: {args}")
        # In production, this would trigger UI confirmation dialog
        return True  # For development
    
    def register_confirmation_handler(self, action: str, handler: callable):
        """Register a confirmation handler for an action"""
        self.confirmation_handlers[action] = handler


# ============================================================================
# Encryption Utilities
# ============================================================================

class EncryptionManager:
    """Data encryption utilities"""
    
    def __init__(self, key: Optional[bytes] = None):
        """Initialize with encryption key or generate new one"""
        if key is None:
            key = os.getenv("ENCRYPTION_KEY")
            if key:
                key = key.encode()
            else:
                key = Fernet.generate_key()
        
        self.cipher = Fernet(key)
        self.key = key
    
    def encrypt(self, data: str) -> str:
        """Encrypt a string"""
        encrypted = self.cipher.encrypt(data.encode())
        return encrypted.decode()
    
    def decrypt(self, encrypted_data: str) -> str:
        """Decrypt a string"""
        decrypted = self.cipher.decrypt(encrypted_data.encode())
        return decrypted.decode()
    
    def encrypt_dict(self, data: Dict[str, Any]) -> str:
        """Encrypt a dictionary"""
        import json
        json_str = json.dumps(data)
        return self.encrypt(json_str)
    
    def decrypt_dict(self, encrypted_data: str) -> Dict[str, Any]:
        """Decrypt to dictionary"""
        import json
        json_str = self.decrypt(encrypted_data)
        return json.loads(json_str)
    
    @staticmethod
    def hash_password(password: str, salt: Optional[bytes] = None) -> tuple[str, str]:
        """Hash a password with PBKDF2"""
        if salt is None:
            salt = secrets.token_bytes(32)
        
        kdf = PBKDF2(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        
        key = kdf.derive(password.encode())
        return key.hex(), salt.hex()
    
    @staticmethod
    def verify_password(password: str, hashed: str, salt: str) -> bool:
        """Verify a password against hash"""
        new_hash, _ = EncryptionManager.hash_password(
            password,
            bytes.fromhex(salt)
        )
        return secrets.compare_digest(new_hash, hashed)
    
    @staticmethod
    def generate_api_key() -> str:
        """Generate a secure API key"""
        return secrets.token_urlsafe(32)


# ============================================================================
# Secure Storage
# ============================================================================

class SecureStorage:
    """Secure storage for sensitive data"""
    
    def __init__(self, encryption_manager: EncryptionManager):
        self.encryption = encryption_manager
        self.storage: Dict[str, str] = {}
    
    def store(self, key: str, value: str, encrypted: bool = True):
        """Store a value (optionally encrypted)"""
        if encrypted:
            value = self.encryption.encrypt(value)
        self.storage[key] = value
    
    def retrieve(self, key: str, encrypted: bool = True) -> Optional[str]:
        """Retrieve a value (optionally decrypt)"""
        value = self.storage.get(key)
        if value and encrypted:
            value = self.encryption.decrypt(value)
        return value
    
    def delete(self, key: str):
        """Delete a stored value"""
        if key in self.storage:
            del self.storage[key]
    
    def store_api_key(self, service: str, api_key: str):
        """Store an API key securely"""
        self.store(f"api_key:{service}", api_key, encrypted=True)
    
    def get_api_key(self, service: str) -> Optional[str]:
        """Retrieve an API key"""
        return self.retrieve(f"api_key:{service}", encrypted=True)


# ============================================================================
# Example Usage
# ============================================================================

def example_usage():
    """Example of security framework usage"""
    
    # JWT Management
    print("=== JWT Management ===")
    jwt_manager = JWTManager()
    
    token = jwt_manager.create_token(
        user_id="user123",
        scopes=["calendar.read", "calendar.write", "files.read"],
        session_id="session456",
        device_id="desktop789"
    )
    print(f"Token created: {token[:50]}...")
    
    payload = jwt_manager.verify_token(token)
    print(f"Token verified: user={payload.sub}, scopes={payload.scopes}")
    
    # Permission Management
    print("\n=== Permission Management ===")
    perm_manager = PermissionManager()
    
    user_scopes = ["calendar.write", "files.read"]
    
    # This will pass
    try:
        perm_manager.check_permission(user_scopes, ["calendar.read"])
        print("✅ Permission granted: calendar.read")
    except PermissionDenied as e:
        print(f"❌ {e}")
    
    # This will fail
    try:
        perm_manager.check_permission(user_scopes, ["files.delete"])
        print("✅ Permission granted: files.delete")
    except PermissionDenied as e:
        print(f"❌ {e}")
    
    # Encryption
    print("\n=== Encryption ===")
    encryption = EncryptionManager()
    
    sensitive_data = "my-secret-api-key-12345"
    encrypted = encryption.encrypt(sensitive_data)
    print(f"Encrypted: {encrypted[:50]}...")
    
    decrypted = encryption.decrypt(encrypted)
    print(f"Decrypted: {decrypted}")
    assert decrypted == sensitive_data
    
    # Password hashing
    print("\n=== Password Hashing ===")
    password = "my_secure_password"
    hashed, salt = EncryptionManager.hash_password(password)
    print(f"Hash: {hashed[:50]}...")
    print(f"Salt: {salt[:50]}...")
    
    is_valid = EncryptionManager.verify_password(password, hashed, salt)
    print(f"Password valid: {is_valid}")
    
    # Secure storage
    print("\n=== Secure Storage ===")
    storage = SecureStorage(encryption)
    
    storage.store_api_key("openai", "sk-abc123")
    storage.store_api_key("elevenlabs", "el-xyz789")
    
    openai_key = storage.get_api_key("openai")
    print(f"Retrieved OpenAI key: {openai_key}")


if __name__ == "__main__":
    example_usage()
