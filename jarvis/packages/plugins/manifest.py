"""
Plugin Manifest Schema and Validator
Defines the structure for JARVIS plugins
"""

from typing import Any, Dict, List, Optional
from enum import Enum
from pydantic import BaseModel, Field, HttpUrl, validator
import json
import jsonschema


class PermissionScope(str, Enum):
    """Permission scopes"""
    # File system
    FILES_READ = "files.read"
    FILES_WRITE = "files.write"
    FILES_DELETE = "files.delete"
    
    # Calendar
    CALENDAR_READ = "calendar.read"
    CALENDAR_WRITE = "calendar.write"
    
    # Email
    EMAIL_READ = "email.read"
    EMAIL_SEND = "email.send"
    
    # System
    SYSTEM_CONTROL = "system.control"
    SYSTEM_INFO = "system.info"
    
    # Network
    NETWORK_ACCESS = "network.access"
    NETWORK_UNRESTRICTED = "network.unrestricted"
    
    # Application control
    APP_LAUNCH = "app.launch"
    APP_CONTROL = "app.control"
    
    # Clipboard
    CLIPBOARD_READ = "clipboard.read"
    CLIPBOARD_WRITE = "clipboard.write"
    
    # Notifications
    NOTIFICATIONS_SEND = "notifications.send"


class CapabilityInputSchema(BaseModel):
    """JSON Schema for capability input"""
    type: str = "object"
    properties: Dict[str, Any]
    required: List[str] = Field(default_factory=list)
    
    class Config:
        extra = "allow"


class CapabilityOutputSchema(BaseModel):
    """JSON Schema for capability output"""
    type: str = "object"
    properties: Dict[str, Any]
    
    class Config:
        extra = "allow"


class Capability(BaseModel):
    """Plugin capability definition"""
    name: str = Field(..., description="Unique capability name")
    description: str = Field(..., description="Human-readable description")
    input_schema: CapabilityInputSchema = Field(..., description="Input parameter schema")
    output_schema: CapabilityOutputSchema = Field(..., description="Output schema")
    requires_confirmation: bool = Field(default=False, description="Requires user confirmation")
    scopes: List[PermissionScope] = Field(..., description="Required permission scopes")
    timeout: Optional[int] = Field(default=30000, description="Execution timeout in ms")
    
    @validator("name")
    def validate_name(cls, v):
        if not v.replace("_", "").replace("-", "").isalnum():
            raise ValueError("Capability name must be alphanumeric (with _ or -)")
        return v


class NetworkPermissions(BaseModel):
    """Network access permissions"""
    allowed_domains: List[str] = Field(default_factory=list, description="Allowed domains (* for wildcard)")
    protocols: List[str] = Field(default=["https"], description="Allowed protocols")
    max_requests_per_minute: Optional[int] = Field(default=60, description="Rate limit")


class FilesystemPermissions(BaseModel):
    """Filesystem access permissions"""
    allowed_paths: List[str] = Field(default_factory=list, description="Allowed paths")
    operations: List[str] = Field(default=["read"], description="Allowed operations")


class SystemPermissions(BaseModel):
    """System API access permissions"""
    allowed_apis: List[str] = Field(default_factory=list, description="Allowed system APIs")
    denied_apis: List[str] = Field(default_factory=list, description="Explicitly denied APIs")


class Permissions(BaseModel):
    """Plugin permissions"""
    scopes: List[PermissionScope] = Field(..., description="Permission scopes")
    sensitive_data: List[str] = Field(default_factory=list, description="Types of sensitive data accessed")
    network_access: bool = Field(default=False, description="Requires network access")
    network: Optional[NetworkPermissions] = None
    filesystem: Optional[FilesystemPermissions] = None
    system: Optional[SystemPermissions] = None


class LifecycleConfig(BaseModel):
    """Plugin lifecycle configuration"""
    startup: str = Field(..., description="Startup command")
    health_check: str = Field(default="/health", description="Health check endpoint")
    shutdown: str = Field(default="SIGTERM", description="Shutdown signal")
    restart_on_failure: bool = Field(default=True, description="Auto-restart on failure")


class PluginManifest(BaseModel):
    """Complete plugin manifest"""
    name: str = Field(..., description="Plugin name")
    version: str = Field(..., description="Semantic version")
    description: str = Field(..., description="Plugin description")
    author: str = Field(..., description="Author name")
    homepage: Optional[HttpUrl] = Field(None, description="Plugin homepage")
    repository: Optional[HttpUrl] = Field(None, description="Source repository")
    
    capabilities: List[Capability] = Field(..., description="Plugin capabilities")
    permissions: Permissions = Field(..., description="Required permissions")
    lifecycle: LifecycleConfig = Field(..., description="Lifecycle configuration")
    
    # Runtime requirements
    runtime: str = Field(default="python", description="Runtime environment")
    runtime_version: Optional[str] = Field(None, description="Minimum runtime version")
    dependencies: Dict[str, str] = Field(default_factory=dict, description="Package dependencies")
    
    # Metadata
    icon: Optional[str] = Field(None, description="Plugin icon path")
    category: Optional[str] = Field(None, description="Plugin category")
    tags: List[str] = Field(default_factory=list, description="Search tags")
    
    @validator("version")
    def validate_version(cls, v):
        parts = v.split(".")
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            raise ValueError("Version must be semantic (e.g., 1.0.0)")
        return v


class ManifestValidator:
    """Validator for plugin manifests"""
    
    @staticmethod
    def validate_manifest(manifest_dict: Dict[str, Any]) -> PluginManifest:
        """Validate and parse a manifest dictionary"""
        try:
            manifest = PluginManifest(**manifest_dict)
            return manifest
        except Exception as e:
            raise ValueError(f"Invalid manifest: {e}")
    
    @staticmethod
    def validate_manifest_file(file_path: str) -> PluginManifest:
        """Validate a manifest JSON file"""
        try:
            with open(file_path, "r") as f:
                manifest_dict = json.load(f)
            return ManifestValidator.validate_manifest(manifest_dict)
        except FileNotFoundError:
            raise ValueError(f"Manifest file not found: {file_path}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in manifest: {e}")
    
    @staticmethod
    def check_security(manifest: PluginManifest) -> List[str]:
        """Security audit of manifest"""
        warnings = []
        
        # Check for dangerous permissions
        if PermissionScope.FILES_DELETE in manifest.permissions.scopes:
            warnings.append("Plugin has file deletion permissions")
        
        if PermissionScope.NETWORK_UNRESTRICTED in manifest.permissions.scopes:
            warnings.append("Plugin has unrestricted network access")
        
        if PermissionScope.SYSTEM_CONTROL in manifest.permissions.scopes:
            warnings.append("Plugin has system control permissions")
        
        # Check network permissions
        if manifest.permissions.network_access:
            if not manifest.permissions.network:
                warnings.append("Network access enabled but no restrictions defined")
            elif "*" in manifest.permissions.network.allowed_domains:
                warnings.append("Plugin allows access to all domains")
        
        # Check filesystem permissions
        if manifest.permissions.filesystem:
            if any("*" in path for path in manifest.permissions.filesystem.allowed_paths):
                warnings.append("Plugin has wildcard filesystem access")
        
        return warnings


# Example manifest
EXAMPLE_MANIFEST = {
    "name": "calendar",
    "version": "1.0.0",
    "description": "Calendar management plugin",
    "author": "JARVIS Team",
    "homepage": "https://jarvis-ai.dev/plugins/calendar",
    "capabilities": [
        {
            "name": "create_event",
            "description": "Create a calendar event",
            "input_schema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "start": {"type": "string", "format": "date-time"},
                    "end": {"type": "string", "format": "date-time"},
                    "attendees": {"type": "array", "items": {"type": "string"}}
                },
                "required": ["title", "start"]
            },
            "output_schema": {
                "type": "object",
                "properties": {
                    "event_id": {"type": "string"},
                    "status": {"type": "string"}
                }
            },
            "requires_confirmation": True,
            "scopes": ["calendar.write"]
        }
    ],
    "permissions": {
        "scopes": ["calendar.read", "calendar.write"],
        "sensitive_data": ["calendar_access"],
        "network_access": True,
        "network": {
            "allowed_domains": ["*.google.com", "*.microsoft.com"],
            "protocols": ["https"]
        }
    },
    "lifecycle": {
        "startup": "npm start",
        "health_check": "/health",
        "shutdown": "SIGTERM"
    },
    "runtime": "node",
    "runtime_version": ">=18.0.0"
}


if __name__ == "__main__":
    # Test validation
    manifest = ManifestValidator.validate_manifest(EXAMPLE_MANIFEST)
    print("✅ Manifest valid")
    print(f"Plugin: {manifest.name} v{manifest.version}")
    print(f"Capabilities: {len(manifest.capabilities)}")
    
    # Security audit
    warnings = ManifestValidator.check_security(manifest)
    if warnings:
        print("\n⚠️  Security warnings:")
        for warning in warnings:
            print(f"  - {warning}")
    else:
        print("\n✅ No security warnings")
