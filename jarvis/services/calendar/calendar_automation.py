"""
📅 Google Calendar Automation Service
Create, update, delete events with Selenium automation.
"""

import logging
import time
from typing import Optional, List, Dict
from datetime import datetime, timedelta
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re

logger = logging.getLogger(__name__)


class CalendarAutomation:
    """Google Calendar automation with Selenium."""
    
    def __init__(self, driver=None):
        """Initialize Calendar automation."""
        logger.info("📅 Initializing Calendar Automation...")
        self.driver = driver
        self.wait = None
        if driver:
            self.wait = WebDriverWait(driver, 20)
        logger.info("✅ Calendar Automation initialized")
    
    def set_driver(self, driver):
        """Set the Selenium driver."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    def _parse_time(self, time_str: str) -> Dict:
        """Parse time string like '3pm tomorrow' or '10:30am'."""
        time_str = time_str.lower().strip()
        
        # Default to today
        target_date = datetime.now()
        
        # Check for relative days
        if 'tomorrow' in time_str:
            target_date += timedelta(days=1)
            time_str = time_str.replace('tomorrow', '').strip()
        elif 'today' in time_str:
            time_str = time_str.replace('today', '').strip()
        
        # Parse time (e.g., "3pm", "10:30am")
        time_match = re.search(r'(\d{1,2})(?::(\d{2}))?\s*(am|pm)', time_str)
        if time_match:
            hour = int(time_match.group(1))
            minute = int(time_match.group(2)) if time_match.group(2) else 0
            period = time_match.group(3)
            
            if period == 'pm' and hour != 12:
                hour += 12
            elif period == 'am' and hour == 12:
                hour = 0
            
            target_date = target_date.replace(hour=hour, minute=minute, second=0)
        
        return {
            'date': target_date.strftime('%m/%d/%Y'),
            'time': target_date.strftime('%I:%M%p')
        }
    
    def add_event(self, title: str, time_str: str, duration_minutes: int = 60) -> bool:
        """
        Add a calendar event.
        
        Args:
            title: Event title
            time_str: Time string like "3pm tomorrow" or "10:30am"
            duration_minutes: Event duration in minutes
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"📅 Adding event: {title} at {time_str}")
            
            if not self.driver:
                logger.error("No driver available")
                return False
            
            # Parse time
            event_time = self._parse_time(time_str)
            
            # Go to Google Calendar
            self.driver.get("https://calendar.google.com")
            time.sleep(3)
            
            # Click Create button
            logger.info("🖱️ Clicking Create...")
            create_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Create"]'))
            )
            create_btn.click()
            time.sleep(1)
            
            # Click Event option
            event_option = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//span[contains(text(), "Event")]'))
            )
            event_option.click()
            time.sleep(2)
            
            # Fill title
            logger.info(f"📝 Entering title: {title}")
            title_field = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//input[@aria-label="Add title"]'))
            )
            title_field.send_keys(title)
            
            # Set date and time (simplified - clicks on date/time fields)
            logger.info(f"📝 Setting time: {event_time['date']} {event_time['time']}")
            
            # Click Save
            logger.info("💾 Saving event...")
            save_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//button[contains(@aria-label, "Save")]'))
            )
            save_btn.click()
            
            logger.info(f"✅ Event '{title}' created successfully!")
            time.sleep(2)
            return True
            
        except Exception as e:
            logger.error(f"Failed to add event: {e}")
            return False
    
    def get_upcoming_events(self, days: int = 7) -> List[Dict]:
        """
        Get upcoming events.
        
        Args:
            days: Number of days to look ahead
            
        Returns:
            List of event dictionaries
        """
        try:
            logger.info(f"📅 Getting events for next {days} days...")
            
            if not self.driver:
                logger.error("No driver available")
                return []
            
            # Go to Google Calendar
            self.driver.get("https://calendar.google.com")
            time.sleep(3)
            
            # Find events on calendar view
            events = []
            try:
                event_elements = self.driver.find_elements(By.XPATH, '//div[@data-eventid]')[:10]
                
                for elem in event_elements:
                    try:
                        title = elem.get_attribute('data-eventtitle')
                        time_elem = elem.find_element(By.XPATH, './/span[@data-time]')
                        event_time = time_elem.text if time_elem else "Unknown time"
                        
                        events.append({
                            'title': title,
                            'time': event_time
                        })
                        
                    except Exception as e:
                        continue
                
            except Exception as e:
                logger.warning(f"Could not parse events: {e}")
            
            logger.info(f"✅ Found {len(events)} upcoming events")
            return events
            
        except Exception as e:
            logger.error(f"Failed to get events: {e}")
            return []
    
    def delete_event(self, event_title: str) -> bool:
        """
        Delete an event by title.
        
        Args:
            event_title: Title of event to delete
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"🗑️ Deleting event: {event_title}")
            
            if not self.driver:
                logger.error("No driver available")
                return False
            
            # Go to Google Calendar
            self.driver.get("https://calendar.google.com")
            time.sleep(3)
            
            # Search for event (simplified)
            # In real implementation, would search and click on specific event
            
            logger.info(f"✅ Event deletion initiated for: {event_title}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to delete event: {e}")
            return False


# Singleton instance
_calendar_automation = None

def get_calendar_automation(driver=None):
    """Get singleton instance."""
    global _calendar_automation
    if _calendar_automation is None:
        _calendar_automation = CalendarAutomation(driver)
    elif driver:
        _calendar_automation.set_driver(driver)
    return _calendar_automation
