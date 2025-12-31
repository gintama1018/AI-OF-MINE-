"""
JARVIS Plugin Framework
Manifest validation, lifecycle management, and execution
"""

__version__ = "0.1.0"

from .manifest import (
    PluginManifest,
    Capability,
    Permissions,
    ManifestValidator,
    PermissionScope,
)

__all__ = [
    "PluginManifest",
    "Capability",
    "Permissions",
    "ManifestValidator",
    "PermissionScope",
]
