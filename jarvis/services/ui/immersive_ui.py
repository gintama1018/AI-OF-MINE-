"""
💻 IMMERSIVE INTERFACE LAYER
3D animated UI with Siri-like orb, holographic dashboard, and WebGL effects.

Features:
- Siri-like orb with fluid wave animations
- Floating notification cards with live tiles
- 3D rotating holographic dashboard
- Voice wave visualization (reacts to audio/music)
- Optional AR view support
- Glassmorphism and modern UI effects
"""

import logging
from typing import Dict, List, Optional, Tuple
from pathlib import Path
import json
from datetime import datetime
from enum import Enum

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class UITheme(Enum):
    """Visual themes for the interface."""
    DARK = "dark"           # Dark mode (default)
    LIGHT = "light"         # Light mode
    CYBERPUNK = "cyberpunk" # Neon colors, futuristic
    MINIMAL = "minimal"     # Clean, simple
    HOLOGRAPHIC = "holographic"  # Sci-fi, transparent


class OrbState(Enum):
    """States of the Siri-like orb."""
    IDLE = "idle"           # Gentle pulsing
    LISTENING = "listening" # Active wave animation
    THINKING = "thinking"   # Processing animation
    SPEAKING = "speaking"   # Talking animation
    ALERT = "alert"         # Notification/warning
    ERROR = "error"         # Error state


class ImmersiveUI:
    """
    3D immersive interface with dynamic animations and effects.
    """
    
    def __init__(self, theme: UITheme = UITheme.DARK):
        """Initialize the immersive UI system."""
        logger.info("🎨 Initializing Immersive Interface Layer...")
        
        self.theme = theme
        self.orb_state = OrbState.IDLE
        
        # UI state
        self.notifications: List[Dict] = []
        self.live_tiles: List[Dict] = []
        self.system_stats: Dict = {}
        
        # Animation settings
        self.animation_speed = 1.0
        self.orb_color = self._get_theme_colors()["primary"]
        
        # Audio visualization
        self.audio_reactive = True
        self.audio_data: List[float] = []
        
        # Dashboard settings
        self.dashboard_rotation = 0  # Degrees
        self.show_holographic = True
        
        logger.info(f"✅ Immersive UI initialized (Theme: {theme.value})")
    
    def _get_theme_colors(self) -> Dict[str, str]:
        """Get color palette for current theme."""
        themes = {
            UITheme.DARK: {
                "primary": "#00D9FF",      # Cyan
                "secondary": "#B026FF",    # Purple
                "accent": "#FF6B9D",       # Pink
                "background": "#0A0E27",   # Dark blue-black
                "surface": "#1A1F3A",      # Dark surface
                "text": "#FFFFFF",         # White
                "glow": "#00D9FF80",       # Cyan with transparency
            },
            UITheme.CYBERPUNK: {
                "primary": "#FF00FF",      # Magenta
                "secondary": "#00FFFF",    # Cyan
                "accent": "#FFFF00",       # Yellow
                "background": "#000000",   # Pure black
                "surface": "#1A0033",      # Dark purple
                "text": "#FFFFFF",
                "glow": "#FF00FF80",
            },
            UITheme.HOLOGRAPHIC: {
                "primary": "#4DFFC3",      # Aqua
                "secondary": "#A64DFF",    # Purple
                "accent": "#FFD24D",       # Gold
                "background": "#00001480", # Transparent dark
                "surface": "#FFFFFF10",    # Glass effect
                "text": "#E0FFFF",         # Light cyan
                "glow": "#4DFFC380",
            },
        }
        
        return themes.get(self.theme, themes[UITheme.DARK])
    
    def set_orb_state(self, state: OrbState):
        """Change the orb's visual state."""
        self.orb_state = state
        logger.info(f"🔮 Orb state: {state.value}")
    
    def get_orb_animation_params(self) -> Dict:
        """
        Get animation parameters for the Siri-like orb based on current state.
        
        Returns:
            Animation parameters for WebGL/Three.js
        """
        animations = {
            OrbState.IDLE: {
                "wave_amplitude": 0.2,
                "wave_frequency": 1.0,
                "pulse_speed": 0.5,
                "particle_count": 50,
                "glow_intensity": 0.5,
                "rotation_speed": 0.2,
                "color": self.orb_color,
                "size": 1.0,
            },
            OrbState.LISTENING: {
                "wave_amplitude": 0.6,
                "wave_frequency": 2.5,
                "pulse_speed": 1.5,
                "particle_count": 100,
                "glow_intensity": 0.8,
                "rotation_speed": 0.5,
                "color": "#00FF88",  # Green
                "size": 1.2,
            },
            OrbState.THINKING: {
                "wave_amplitude": 0.4,
                "wave_frequency": 3.0,
                "pulse_speed": 2.0,
                "particle_count": 150,
                "glow_intensity": 0.7,
                "rotation_speed": 1.0,
                "color": "#FFB84D",  # Orange
                "size": 1.0,
                "sparkle": True,
            },
            OrbState.SPEAKING: {
                "wave_amplitude": 0.8,
                "wave_frequency": 4.0,
                "pulse_speed": 1.0,
                "particle_count": 80,
                "glow_intensity": 0.9,
                "rotation_speed": 0.3,
                "color": "#4D9FFF",  # Blue
                "size": 1.1,
                "voice_reactive": True,
            },
            OrbState.ALERT: {
                "wave_amplitude": 0.5,
                "wave_frequency": 2.0,
                "pulse_speed": 2.5,
                "particle_count": 60,
                "glow_intensity": 1.0,
                "rotation_speed": 0.4,
                "color": "#FFD700",  # Gold
                "size": 1.15,
                "pulsing": True,
            },
            OrbState.ERROR: {
                "wave_amplitude": 0.3,
                "wave_frequency": 1.5,
                "pulse_speed": 1.0,
                "particle_count": 40,
                "glow_intensity": 0.6,
                "rotation_speed": 0.1,
                "color": "#FF4D4D",  # Red
                "size": 0.9,
                "shake": True,
            },
        }
        
        params = animations[self.orb_state].copy()
        params["timestamp"] = datetime.now().isoformat()
        params["audio_reactive"] = self.audio_reactive
        
        return params
    
    def add_notification(self, title: str, message: str, type: str = "info", duration: int = 5000):
        """
        Add a floating notification card.
        
        Args:
            title: Notification title
            message: Notification message
            type: Type (info, success, warning, error)
            duration: Display duration in ms
        """
        notification = {
            "id": f"notif_{len(self.notifications)}_{int(datetime.now().timestamp())}",
            "title": title,
            "message": message,
            "type": type,
            "timestamp": datetime.now().isoformat(),
            "duration": duration,
            "icon": self._get_notification_icon(type),
            "color": self._get_notification_color(type),
        }
        
        self.notifications.append(notification)
        logger.info(f"📢 Notification added: {title}")
        
        return notification
    
    def _get_notification_icon(self, type: str) -> str:
        """Get emoji icon for notification type."""
        icons = {
            "info": "ℹ️",
            "success": "✅",
            "warning": "⚠️",
            "error": "❌",
            "task": "📋",
            "reminder": "🔔",
            "achievement": "🏆",
        }
        return icons.get(type, "📌")
    
    def _get_notification_color(self, type: str) -> str:
        """Get color for notification type."""
        colors = {
            "info": "#00D9FF",
            "success": "#00FF88",
            "warning": "#FFB84D",
            "error": "#FF4D4D",
            "task": "#B026FF",
            "reminder": "#FFD700",
        }
        return colors.get(type, "#00D9FF")
    
    def add_live_tile(self, title: str, value: str, icon: str = "📊", update_interval: int = 1000):
        """
        Add a live tile (dynamic info card).
        
        Args:
            title: Tile title (e.g., "CPU Usage")
            value: Current value (e.g., "45%")
            icon: Emoji or icon
            update_interval: Update frequency in ms
        """
        tile = {
            "id": f"tile_{len(self.live_tiles)}",
            "title": title,
            "value": value,
            "icon": icon,
            "update_interval": update_interval,
            "last_update": datetime.now().isoformat(),
        }
        
        self.live_tiles.append(tile)
        return tile
    
    def update_live_tile(self, tile_id: str, new_value: str):
        """Update a live tile's value."""
        for tile in self.live_tiles:
            if tile["id"] == tile_id:
                tile["value"] = new_value
                tile["last_update"] = datetime.now().isoformat()
                break
    
    def get_holographic_dashboard(self) -> Dict:
        """
        Get data for 3D holographic dashboard display.
        
        Returns:
            Dashboard configuration with 3D elements
        """
        import psutil
        
        # Collect system stats
        self.system_stats = {
            "cpu": {
                "usage": psutil.cpu_percent(interval=0.1),
                "cores": psutil.cpu_count(),
                "freq": psutil.cpu_freq().current if psutil.cpu_freq() else 0,
            },
            "memory": {
                "used": psutil.virtual_memory().percent,
                "total_gb": round(psutil.virtual_memory().total / (1024**3), 1),
                "available_gb": round(psutil.virtual_memory().available / (1024**3), 1),
            },
            "disk": {
                "used": psutil.disk_usage('/').percent,
                "total_gb": round(psutil.disk_usage('/').total / (1024**3), 1),
            },
            "network": {
                "sent_mb": round(psutil.net_io_counters().bytes_sent / (1024**2), 1),
                "recv_mb": round(psutil.net_io_counters().bytes_recv / (1024**2), 1),
            },
        }
        
        # Create 3D dashboard structure
        dashboard = {
            "type": "holographic_sphere",
            "rotation": self.dashboard_rotation,
            "elements": [
                {
                    "position": "top",
                    "label": "CPU",
                    "value": f"{self.system_stats['cpu']['usage']:.1f}%",
                    "color": self._get_status_color(self.system_stats['cpu']['usage']),
                    "icon": "⚡",
                    "angle": 0,
                },
                {
                    "position": "right",
                    "label": "RAM",
                    "value": f"{self.system_stats['memory']['used']:.1f}%",
                    "color": self._get_status_color(self.system_stats['memory']['used']),
                    "icon": "🧠",
                    "angle": 90,
                },
                {
                    "position": "bottom",
                    "label": "DISK",
                    "value": f"{self.system_stats['disk']['used']:.1f}%",
                    "color": self._get_status_color(self.system_stats['disk']['used']),
                    "icon": "💾",
                    "angle": 180,
                },
                {
                    "position": "left",
                    "label": "NET",
                    "value": f"↓{self.system_stats['network']['recv_mb']}MB",
                    "color": "#00D9FF",
                    "icon": "🌐",
                    "angle": 270,
                },
            ],
            "center": {
                "label": "JARVIS",
                "status": "ONLINE",
                "uptime": self._get_uptime(),
            },
        }
        
        return dashboard
    
    def _get_status_color(self, percentage: float) -> str:
        """Get color based on usage percentage."""
        if percentage < 50:
            return "#00FF88"  # Green - good
        elif percentage < 75:
            return "#FFB84D"  # Orange - warning
        else:
            return "#FF4D4D"  # Red - critical
    
    def _get_uptime(self) -> str:
        """Get system uptime."""
        import psutil
        boot_time = datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.now() - boot_time
        hours = int(uptime.total_seconds() // 3600)
        return f"{hours}h"
    
    def get_voice_wave_data(self, audio_samples: List[float]) -> Dict:
        """
        Get visualization data for voice wave animation.
        
        Args:
            audio_samples: Audio amplitude samples
            
        Returns:
            Wave visualization parameters
        """
        if not audio_samples:
            # Generate idle wave
            import math
            audio_samples = [
                math.sin(i * 0.1) * 0.3 
                for i in range(50)
            ]
        
        # Store for reactive animations
        self.audio_data = audio_samples[-100:]  # Keep last 100 samples
        
        return {
            "samples": audio_samples,
            "frequency_bands": self._analyze_frequency_bands(audio_samples),
            "peak_amplitude": max(abs(x) for x in audio_samples) if audio_samples else 0,
            "average_amplitude": sum(abs(x) for x in audio_samples) / len(audio_samples) if audio_samples else 0,
            "beat_detected": self._detect_beat(audio_samples),
            "visualization_type": "fluid_wave",
        }
    
    def _analyze_frequency_bands(self, samples: List[float]) -> Dict:
        """Analyze audio into frequency bands (bass, mid, treble)."""
        # Simplified frequency analysis
        third = len(samples) // 3
        return {
            "bass": sum(abs(x) for x in samples[:third]) / third if third > 0 else 0,
            "mid": sum(abs(x) for x in samples[third:2*third]) / third if third > 0 else 0,
            "treble": sum(abs(x) for x in samples[2*third:]) / third if third > 0 else 0,
        }
    
    def _detect_beat(self, samples: List[float]) -> bool:
        """Simple beat detection."""
        if len(samples) < 10:
            return False
        
        recent_avg = sum(abs(x) for x in samples[-10:]) / 10
        overall_avg = sum(abs(x) for x in samples) / len(samples)
        
        return recent_avg > overall_avg * 1.5
    
    def rotate_dashboard(self, degrees: float):
        """Rotate the holographic dashboard."""
        self.dashboard_rotation = (self.dashboard_rotation + degrees) % 360
    
    def set_theme(self, theme: UITheme):
        """Change the UI theme."""
        self.theme = theme
        self.orb_color = self._get_theme_colors()["primary"]
        logger.info(f"🎨 Theme changed to: {theme.value}")
    
    def export_ui_state(self) -> Dict:
        """
        Export complete UI state for rendering.
        
        Returns:
            Complete UI configuration
        """
        return {
            "theme": self.theme.value,
            "colors": self._get_theme_colors(),
            "orb": {
                "state": self.orb_state.value,
                "animation": self.get_orb_animation_params(),
            },
            "notifications": self.notifications[-5:],  # Last 5 notifications
            "live_tiles": self.live_tiles,
            "dashboard": self.get_holographic_dashboard() if self.show_holographic else None,
            "audio_reactive": self.audio_reactive,
            "timestamp": datetime.now().isoformat(),
        }


def demo_immersive_ui():
    """Demo the immersive UI system."""
    print("\n" + "="*70)
    print("🎨 IMMERSIVE INTERFACE DEMO")
    print("="*70 + "\n")
    
    ui = ImmersiveUI(theme=UITheme.DARK)
    
    # Test orb states
    print("🔮 ORB STATE ANIMATIONS:")
    for state in OrbState:
        ui.set_orb_state(state)
        params = ui.get_orb_animation_params()
        print(f"\n   {state.value.upper()}:")
        print(f"      Wave: {params['wave_amplitude']} amplitude, {params['wave_frequency']} frequency")
        print(f"      Color: {params['color']}, Glow: {params['glow_intensity']}")
        print(f"      Particles: {params['particle_count']}, Size: {params['size']}")
    
    # Test notifications
    print("\n\n📢 NOTIFICATIONS:")
    ui.add_notification("Welcome!", "JARVIS is ready", "success")
    ui.add_notification("Task Complete", "File organized successfully", "success")
    ui.add_notification("Warning", "High CPU usage detected", "warning")
    
    for notif in ui.notifications:
        print(f"   {notif['icon']} {notif['title']}: {notif['message']}")
    
    # Test live tiles
    print("\n\n📊 LIVE TILES:")
    ui.add_live_tile("CPU Usage", "45%", "⚡")
    ui.add_live_tile("Memory", "8.2GB", "🧠")
    ui.add_live_tile("Tasks", "12 pending", "📋")
    
    for tile in ui.live_tiles:
        print(f"   {tile['icon']} {tile['title']}: {tile['value']}")
    
    # Test holographic dashboard
    print("\n\n🌐 HOLOGRAPHIC DASHBOARD:")
    dashboard = ui.get_holographic_dashboard()
    print(f"   Center: {dashboard['center']['label']} - {dashboard['center']['status']}")
    print(f"   Uptime: {dashboard['center']['uptime']}")
    print(f"\n   System Stats:")
    for element in dashboard['elements']:
        print(f"      {element['icon']} {element['label']}: {element['value']} ({element['angle']}°)")
    
    # Test voice wave
    print("\n\n🎵 VOICE WAVE VISUALIZATION:")
    import math
    audio_samples = [math.sin(i * 0.2) * 0.8 for i in range(50)]
    wave_data = ui.get_voice_wave_data(audio_samples)
    print(f"   Peak Amplitude: {wave_data['peak_amplitude']:.2f}")
    print(f"   Frequency Bands:")
    print(f"      Bass: {wave_data['frequency_bands']['bass']:.2f}")
    print(f"      Mid: {wave_data['frequency_bands']['mid']:.2f}")
    print(f"      Treble: {wave_data['frequency_bands']['treble']:.2f}")
    print(f"   Beat Detected: {'Yes' if wave_data['beat_detected'] else 'No'}")
    
    # Export full UI state
    print("\n\n💾 FULL UI STATE:")
    state = ui.export_ui_state()
    print(json.dumps(state, indent=2))
    
    print("\n✅ Immersive UI Demo Complete!\n")


if __name__ == "__main__":
    demo_immersive_ui()
