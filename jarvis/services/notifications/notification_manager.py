"""
🔔 Notification Manager
Push notifications, TTS alerts, Windows notifications.
"""

import logging
from typing import Optional
import pyttsx3
from win10toast import ToastNotifier
import threading

logger = logging.getLogger(__name__)


class NotificationManager:
    """Manage notifications and alerts."""
    
    def __init__(self):
        """Initialize notification manager."""
        logger.info("🔔 Initializing Notification Manager...")
        
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 150)
            self.tts_engine.setProperty('volume', 0.9)
        except:
            self.tts_engine = None
            logger.warning("TTS engine not available")
        
        try:
            self.toaster = ToastNotifier()
        except:
            self.toaster = None
            logger.warning("Windows notifications not available")
        
        logger.info("✅ Notification Manager initialized")
    
    def show_notification(self, title: str, message: str, duration: int = 5) -> bool:
        """
        Show Windows notification.
        
        Args:
            title: Notification title
            message: Notification message
            duration: Duration in seconds
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"🔔 Showing notification: {title}")
            
            if self.toaster:
                # Run in thread to avoid blocking
                thread = threading.Thread(
                    target=self.toaster.show_toast,
                    args=(title, message, None, duration)
                )
                thread.start()
                
                logger.info("✅ Notification shown")
                return True
            else:
                logger.warning("Notifications not available")
                return False
                
        except Exception as e:
            logger.error(f"Failed to show notification: {e}")
            return False
    
    def speak_alert(self, message: str) -> bool:
        """
        Speak alert message using TTS.
        
        Args:
            message: Message to speak
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"🔊 Speaking alert: {message[:50]}...")
            
            if self.tts_engine:
                # Run in thread
                thread = threading.Thread(
                    target=self._speak_thread,
                    args=(message,)
                )
                thread.start()
                
                logger.info("✅ Alert spoken")
                return True
            else:
                logger.warning("TTS not available")
                return False
                
        except Exception as e:
            logger.error(f"Failed to speak alert: {e}")
            return False
    
    def _speak_thread(self, message: str):
        """Speak in separate thread."""
        try:
            self.tts_engine.say(message)
            self.tts_engine.runAndWait()
        except Exception as e:
            logger.error(f"TTS error: {e}")
    
    def urgent_alert(self, title: str, message: str) -> bool:
        """
        Show urgent alert (notification + TTS).
        
        Args:
            title: Alert title
            message: Alert message
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"🚨 URGENT ALERT: {title}")
            
            # Show notification
            self.show_notification(f"🚨 URGENT: {title}", message, duration=10)
            
            # Speak alert
            self.speak_alert(f"Urgent alert. {title}. {message}")
            
            logger.info("✅ Urgent alert triggered")
            return True
            
        except Exception as e:
            logger.error(f"Failed to trigger urgent alert: {e}")
            return False


# Singleton
_notification_manager = None

def get_notification_manager():
    """Get singleton instance."""
    global _notification_manager
    if _notification_manager is None:
        _notification_manager = NotificationManager()
    return _notification_manager
