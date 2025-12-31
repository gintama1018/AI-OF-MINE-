"""
🎴 SMART RESPONSE CARDS - Siri-Style UI Components
Beautiful, animated response cards for different types of content.
"""

from enum import Enum
from typing import Dict, List, Optional, Any
from datetime import datetime
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

class CardType(Enum):
    """Types of response cards"""
    TEXT = "text"                    # Simple text response
    LIST = "list"                    # Bulleted/numbered list
    WEATHER = "weather"              # Weather info with icon
    MUSIC = "music"                  # Music player controls
    CALENDAR = "calendar"            # Calendar event
    REMINDER = "reminder"            # Reminder card
    SYSTEM = "system"                # System info (CPU, RAM, etc)
    IMAGE = "image"                  # Image with caption
    VIDEO = "video"                  # Video thumbnail
    MAP = "map"                      # Map location
    CONTACT = "contact"              # Contact info
    FILE = "file"                    # File info
    LOADING = "loading"              # Loading/processing
    ERROR = "error"                  # Error message
    SUCCESS = "success"              # Success message
    WARNING = "warning"              # Warning message
    SUGGESTION = "suggestion"        # AI suggestion
    COMMAND = "command"              # Command feedback

class CardAnimation(Enum):
    """Animation styles for cards"""
    SLIDE_UP = "slideUp"
    SLIDE_DOWN = "slideDown"
    FADE_IN = "fadeIn"
    SCALE_IN = "scaleIn"
    BOUNCE_IN = "bounceIn"
    FLIP_IN = "flipIn"

class CardIcon(Enum):
    """Icons for different card types"""
    # System
    CHECKMARK = "✓"
    ERROR = "✗"
    WARNING = "⚠"
    INFO = "ℹ"
    
    # Weather
    SUN = "☀"
    CLOUD = "☁"
    RAIN = "🌧"
    SNOW = "❄"
    STORM = "⛈"
    
    # Music
    MUSIC = "🎵"
    PLAY = "▶"
    PAUSE = "⏸"
    NEXT = "⏭"
    PREVIOUS = "⏮"
    
    # Calendar
    CALENDAR = "📅"
    CLOCK = "🕐"
    ALARM = "⏰"
    
    # Files
    FILE = "📄"
    FOLDER = "📁"
    IMAGE = "🖼"
    VIDEO = "🎬"
    
    # Communication
    EMAIL = "📧"
    MESSAGE = "💬"
    PHONE = "📞"
    
    # System
    CPU = "⚙"
    MEMORY = "💾"
    BATTERY = "🔋"
    WIFI = "📶"

@dataclass
class QuickAction:
    """Quick action button on a card"""
    label: str
    action: str                    # Command to execute
    icon: Optional[str] = None
    style: str = "primary"         # primary, secondary, success, danger
    disabled: bool = False

@dataclass
class CardData:
    """Data for a response card"""
    type: CardType
    title: str
    content: Any                   # Can be text, list, dict, etc
    icon: Optional[str] = None
    animation: CardAnimation = CardAnimation.SLIDE_UP
    actions: List[QuickAction] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    duration: Optional[int] = None  # Auto-dismiss after N seconds
    priority: int = 0               # Higher = more important

class ResponseCardBuilder:
    """
    Build beautiful response cards for different scenarios
    """
    
    def __init__(self):
        """Initialize card builder"""
        logger.info("🎴 Initializing Response Card Builder...")
        self.card_history: List[CardData] = []
        logger.info("✅ Response Card Builder initialized")
    
    # ============ SIMPLE CARDS ============
    
    def text_card(
        self, 
        text: str, 
        title: str = "JARVIS",
        icon: Optional[str] = None,
        actions: List[QuickAction] = None
    ) -> CardData:
        """Create a simple text response card"""
        return CardData(
            type=CardType.TEXT,
            title=title,
            content=text,
            icon=icon or CardIcon.INFO.value,
            actions=actions or [],
            animation=CardAnimation.SLIDE_UP
        )
    
    def success_card(self, message: str, title: str = "Success") -> CardData:
        """Create a success message card"""
        return CardData(
            type=CardType.SUCCESS,
            title=title,
            content=message,
            icon=CardIcon.CHECKMARK.value,
            animation=CardAnimation.SCALE_IN,
            duration=3
        )
    
    def error_card(self, message: str, title: str = "Error") -> CardData:
        """Create an error message card"""
        return CardData(
            type=CardType.ERROR,
            title=title,
            content=message,
            icon=CardIcon.ERROR.value,
            animation=CardAnimation.BOUNCE_IN,
            duration=5
        )
    
    def warning_card(self, message: str, title: str = "Warning") -> CardData:
        """Create a warning message card"""
        return CardData(
            type=CardType.WARNING,
            title=title,
            content=message,
            icon=CardIcon.WARNING.value,
            animation=CardAnimation.BOUNCE_IN,
            duration=5
        )
    
    # ============ LIST CARDS ============
    
    def list_card(
        self,
        items: List[str],
        title: str,
        icon: Optional[str] = None,
        numbered: bool = False
    ) -> CardData:
        """Create a list card"""
        return CardData(
            type=CardType.LIST,
            title=title,
            content={
                "items": items,
                "numbered": numbered
            },
            icon=icon or CardIcon.INFO.value,
            animation=CardAnimation.SLIDE_UP
        )
    
    # ============ WEATHER CARDS ============
    
    def weather_card(
        self,
        location: str,
        temperature: float,
        condition: str,
        feels_like: Optional[float] = None,
        humidity: Optional[int] = None,
        wind_speed: Optional[float] = None
    ) -> CardData:
        """Create a weather card"""
        weather_icons = {
            "sunny": CardIcon.SUN.value,
            "clear": CardIcon.SUN.value,
            "cloudy": CardIcon.CLOUD.value,
            "rainy": CardIcon.RAIN.value,
            "rain": CardIcon.RAIN.value,
            "snow": CardIcon.SNOW.value,
            "storm": CardIcon.STORM.value,
        }
        
        icon = weather_icons.get(condition.lower(), CardIcon.CLOUD.value)
        
        content = {
            "location": location,
            "temperature": temperature,
            "condition": condition,
            "feels_like": feels_like,
            "humidity": humidity,
            "wind_speed": wind_speed
        }
        
        return CardData(
            type=CardType.WEATHER,
            title=f"Weather in {location}",
            content=content,
            icon=icon,
            animation=CardAnimation.FADE_IN
        )
    
    # ============ MUSIC CARDS ============
    
    def music_card(
        self,
        title: str,
        artist: str,
        album: Optional[str] = None,
        duration: Optional[int] = None,
        is_playing: bool = False,
        cover_url: Optional[str] = None
    ) -> CardData:
        """Create a music player card"""
        actions = [
            QuickAction("⏮", "previous", icon="⏮", style="secondary"),
            QuickAction(
                "⏸" if is_playing else "▶",
                "pause" if is_playing else "play",
                icon="⏸" if is_playing else "▶",
                style="primary"
            ),
            QuickAction("⏭", "next", icon="⏭", style="secondary"),
        ]
        
        content = {
            "title": title,
            "artist": artist,
            "album": album,
            "duration": duration,
            "is_playing": is_playing,
            "cover_url": cover_url
        }
        
        return CardData(
            type=CardType.MUSIC,
            title="Now Playing",
            content=content,
            icon=CardIcon.MUSIC.value,
            actions=actions,
            animation=CardAnimation.SLIDE_UP
        )
    
    # ============ SYSTEM CARDS ============
    
    def system_card(
        self,
        cpu_percent: float,
        memory_percent: float,
        battery_percent: Optional[float] = None,
        disk_percent: Optional[float] = None
    ) -> CardData:
        """Create a system info card"""
        content = {
            "cpu": cpu_percent,
            "memory": memory_percent,
            "battery": battery_percent,
            "disk": disk_percent
        }
        
        return CardData(
            type=CardType.SYSTEM,
            title="System Status",
            content=content,
            icon=CardIcon.CPU.value,
            animation=CardAnimation.FADE_IN
        )
    
    # ============ CALENDAR/REMINDER CARDS ============
    
    def calendar_card(
        self,
        event_name: str,
        start_time: str,
        end_time: Optional[str] = None,
        location: Optional[str] = None,
        description: Optional[str] = None
    ) -> CardData:
        """Create a calendar event card"""
        content = {
            "event": event_name,
            "start": start_time,
            "end": end_time,
            "location": location,
            "description": description
        }
        
        actions = [
            QuickAction("Open", "open_calendar", style="primary"),
            QuickAction("Remind Me", "set_reminder", style="secondary")
        ]
        
        return CardData(
            type=CardType.CALENDAR,
            title="Upcoming Event",
            content=content,
            icon=CardIcon.CALENDAR.value,
            actions=actions,
            animation=CardAnimation.SLIDE_UP
        )
    
    def reminder_card(
        self,
        task: str,
        time: str,
        priority: str = "normal"
    ) -> CardData:
        """Create a reminder card"""
        content = {
            "task": task,
            "time": time,
            "priority": priority
        }
        
        actions = [
            QuickAction("Done", "complete_reminder", style="success"),
            QuickAction("Snooze", "snooze_reminder", style="secondary")
        ]
        
        return CardData(
            type=CardType.REMINDER,
            title="Reminder",
            content=content,
            icon=CardIcon.ALARM.value,
            actions=actions,
            animation=CardAnimation.BOUNCE_IN,
            priority=1
        )
    
    # ============ SUGGESTION CARDS ============
    
    def suggestion_card(
        self,
        suggestions: List[str],
        context: str = "You might want to:"
    ) -> CardData:
        """Create an AI suggestion card"""
        actions = [
            QuickAction(f"{i+1}. {s}", f"execute_{i}", style="secondary")
            for i, s in enumerate(suggestions[:3])
        ]
        
        return CardData(
            type=CardType.SUGGESTION,
            title="Suggestions",
            content={
                "context": context,
                "suggestions": suggestions
            },
            icon="💡",
            actions=actions,
            animation=CardAnimation.FADE_IN
        )
    
    # ============ FILE CARDS ============
    
    def file_card(
        self,
        filename: str,
        file_type: str,
        size: str,
        path: str,
        thumbnail: Optional[str] = None
    ) -> CardData:
        """Create a file info card"""
        file_icons = {
            "image": CardIcon.IMAGE.value,
            "video": CardIcon.VIDEO.value,
            "document": CardIcon.FILE.value,
            "folder": CardIcon.FOLDER.value
        }
        
        icon = file_icons.get(file_type.lower(), CardIcon.FILE.value)
        
        actions = [
            QuickAction("Open", "open_file", style="primary"),
            QuickAction("Show Location", "show_location", style="secondary")
        ]
        
        content = {
            "filename": filename,
            "type": file_type,
            "size": size,
            "path": path,
            "thumbnail": thumbnail
        }
        
        return CardData(
            type=CardType.FILE,
            title="File",
            content=content,
            icon=icon,
            actions=actions,
            animation=CardAnimation.SLIDE_UP
        )
    
    # ============ LOADING/PROCESSING CARDS ============
    
    def loading_card(self, message: str = "Processing...") -> CardData:
        """Create a loading card"""
        return CardData(
            type=CardType.LOADING,
            title="Please wait",
            content=message,
            icon="⏳",
            animation=CardAnimation.FADE_IN
        )
    
    # ============ UTILITY METHODS ============
    
    def add_to_history(self, card: CardData):
        """Add card to history"""
        self.card_history.append(card)
        # Keep only last 50 cards
        if len(self.card_history) > 50:
            self.card_history = self.card_history[-50:]
    
    def get_card_json(self, card: CardData) -> Dict[str, Any]:
        """Convert card to JSON for frontend"""
        return {
            "type": card.type.value,
            "title": card.title,
            "content": card.content,
            "icon": card.icon,
            "animation": card.animation.value,
            "actions": [
                {
                    "label": a.label,
                    "action": a.action,
                    "icon": a.icon,
                    "style": a.style,
                    "disabled": a.disabled
                }
                for a in card.actions
            ],
            "metadata": card.metadata,
            "timestamp": card.timestamp,
            "duration": card.duration,
            "priority": card.priority
        }

# Singleton instance
_card_builder = None

def get_card_builder() -> ResponseCardBuilder:
    """Get singleton instance of card builder"""
    global _card_builder
    if _card_builder is None:
        _card_builder = ResponseCardBuilder()
    return _card_builder

if __name__ == "__main__":
    # Demo
    print("\n" + "="*70)
    print("🎴 RESPONSE CARDS DEMO")
    print("="*70 + "\n")
    
    builder = ResponseCardBuilder()
    
    # Text card
    print("📝 Text Card:")
    card = builder.text_card("Hello! How can I help you?", title="JARVIS")
    print(f"   {card.icon} {card.title}: {card.content}")
    
    # Success
    print("\n✅ Success Card:")
    card = builder.success_card("Task completed successfully!")
    print(f"   {card.icon} {card.title}: {card.content}")
    
    # Weather
    print("\n🌤 Weather Card:")
    card = builder.weather_card(
        location="New York",
        temperature=72,
        condition="sunny",
        humidity=60
    )
    print(f"   {card.icon} {card.title}")
    print(f"   Temp: {card.content['temperature']}°F, {card.content['condition']}")
    
    # Music
    print("\n🎵 Music Card:")
    card = builder.music_card(
        title="Imagine Dragons",
        artist="Radioactive",
        is_playing=True
    )
    print(f"   {card.icon} {card.title}")
    print(f"   {card.content['title']} - {card.content['artist']}")
    print(f"   Actions: {[a.label for a in card.actions]}")
    
    # System
    print("\n⚙ System Card:")
    card = builder.system_card(cpu_percent=45.2, memory_percent=68.5, battery_percent=85)
    print(f"   {card.icon} {card.title}")
    print(f"   CPU: {card.content['cpu']}%, RAM: {card.content['memory']}%")
    
    # List
    print("\n📋 List Card:")
    card = builder.list_card(
        items=["Open Chrome", "Check email", "Set reminder"],
        title="Available Commands",
        numbered=True
    )
    print(f"   {card.icon} {card.title}")
    for i, item in enumerate(card.content['items'], 1):
        print(f"      {i}. {item}")
    
    print("\n✅ All card types working!\n")
