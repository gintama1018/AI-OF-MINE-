"""
🤖 Advanced Browser Automation
Full control automation: YouTube search & play, WhatsApp messages, form filling, etc.
"""

import logging
import time
from typing import Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

logger = logging.getLogger(__name__)


class AdvancedAutomation:
    """Advanced browser automation with Selenium."""
    
    def __init__(self):
        """Initialize automation."""
        logger.info("🤖 Initializing Advanced Browser Automation...")
        
        self.driver: Optional[webdriver.Chrome] = None
        self.wait: Optional[WebDriverWait] = None
        
        # Chrome user data directory
        self.user_data_dir = os.path.expanduser(r"~\AppData\Local\Google\Chrome\User Data")
        
        logger.info("✅ Advanced Automation initialized")
    
    def _init_driver(self, headless: bool = False, use_profile: bool = False):
        """Initialize Chrome driver."""
        try:
            chrome_options = Options()
            
            # CRITICAL: Don't use profile if Chrome is already running
            # Instead use a fresh session to avoid conflicts
            if use_profile:
                # Create a separate profile directory for Selenium
                selenium_profile = os.path.expanduser(r"~\AppData\Local\Google\Chrome\Selenium Profile")
                chrome_options.add_argument(f"user-data-dir={selenium_profile}")
            
            if headless:
                chrome_options.add_argument("--headless")
            
            # Essential options to prevent crashes
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_argument("--start-maximized")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # User agent to avoid detection
            chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            # Initialize driver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.wait = WebDriverWait(self.driver, 20)
            
            # Remove webdriver flag
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            logger.info("✅ Chrome driver initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize driver: {e}")
            return False
    
    def youtube_search_and_play(self, query: str, autoplay: bool = True) -> bool:
        """
        Search YouTube and automatically play first video.
        
        Args:
            query: Search query
            autoplay: Automatically click first video
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"🎥 YouTube automation: {query}")
            
            # Initialize driver if not already
            if not self.driver:
                success = self._init_driver()
                if not success or not self.driver:
                    logger.error("Failed to initialize Chrome driver")
                    return False
            
            # Go to YouTube
            logger.info("🌐 Navigating to YouTube...")
            self.driver.get("https://www.youtube.com")
            time.sleep(2)
            
            # Find search box
            logger.info("🔍 Finding search box...")
            search_box = self.wait.until(
                EC.presence_of_element_located((By.NAME, "search_query"))
            )
            
            # Type query
            logger.info(f"⌨️ Typing query: {query}")
            search_box.clear()
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            
            logger.info(f"✅ Searched YouTube for: {query}")
            
            if autoplay:
                # Wait for results to load
                logger.info("⏳ Waiting for search results...")
                time.sleep(3)
                
                # Find first video (not ad)
                try:
                    # Try to find first video thumbnail
                    logger.info("🎯 Finding first video...")
                    video = self.wait.until(
                        EC.element_to_be_clickable((By.ID, "video-title"))
                    )
                    
                    # Click to play
                    logger.info("🖱️ Clicking video...")
                    video.click()
                    logger.info("✅ Auto-playing first video")
                    
                except Exception as e:
                    logger.warning(f"Could not auto-play video: {e}")
            
            
            return True
            
        except Exception as e:
            logger.error(f"YouTube automation failed: {e}")
            return False
    
    def whatsapp_send_message(self, contact_name: str, message: str) -> bool:
        """
        Open WhatsApp Web, search contact, and send message.
        
        Args:
            contact_name: Contact name to search
            message: Message to send
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"💬 WhatsApp automation: {contact_name}")
            
            # Initialize driver if not already
            if not self.driver:
                self._init_driver()
            
            # Go to WhatsApp Web
            self.driver.get("https://web.whatsapp.com")
            
            # Wait for QR code scan or already logged in
            logger.info("⏳ Waiting for WhatsApp to load (scan QR if needed)...")
            
            # Wait for search box (indicates logged in)
            search_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
            )
            
            logger.info("✅ WhatsApp loaded")
            time.sleep(2)
            
            # Search for contact
            search_box.click()
            search_box.send_keys(contact_name)
            time.sleep(2)
            
            # Click first contact in results
            try:
                contact = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, f'//span[@title="{contact_name}"]'))
                )
                contact.click()
                logger.info(f"✅ Opened chat with: {contact_name}")
                time.sleep(1)
                
            except:
                # Try alternative method
                contacts = self.driver.find_elements(By.XPATH, '//div[@role="listitem"]')
                if contacts:
                    contacts[0].click()
                    logger.info("✅ Opened first contact")
                    time.sleep(1)
            
            # Find message input box
            message_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
            )
            
            # Type message
            message_box.click()
            message_box.send_keys(message)
            time.sleep(1)
            
            # Send message (Enter key)
            message_box.send_keys(Keys.RETURN)
            
            logger.info(f"✅ Message sent to {contact_name}: {message}")
            return True
            
        except Exception as e:
            logger.error(f"WhatsApp automation failed: {e}")
            return False
    
    def instagram_dm(self, username: str, message: str) -> bool:
        """Send Instagram DM."""
        try:
            logger.info(f"📸 Instagram DM: {username}")
            
            if not self.driver:
                self._init_driver()
            
            # Go to Instagram
            self.driver.get("https://www.instagram.com")
            time.sleep(3)
            
            # Go to direct messages
            self.driver.get(f"https://www.instagram.com/direct/inbox/")
            time.sleep(3)
            
            # Click new message
            new_msg_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Send Message")]'))
            )
            new_msg_btn.click()
            time.sleep(1)
            
            # Search username
            search_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//input[@placeholder="Search..."]'))
            )
            search_box.send_keys(username)
            time.sleep(2)
            
            # Click first result
            first_result = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@role="button"]'))
            )
            first_result.click()
            time.sleep(1)
            
            # Click Next
            next_btn = self.driver.find_element(By.XPATH, '//button[text()="Next"]')
            next_btn.click()
            time.sleep(1)
            
            # Type message
            message_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//textarea[@placeholder="Message..."]'))
            )
            message_box.send_keys(message)
            message_box.send_keys(Keys.RETURN)
            
            logger.info(f"✅ Instagram DM sent to {username}")
            return True
            
        except Exception as e:
            logger.error(f"Instagram DM failed: {e}")
            return False
    
    def google_search_and_open_first(self, query: str) -> bool:
        """Google search and open first result."""
        try:
            logger.info(f"🔍 Google search: {query}")
            
            if not self.driver:
                self._init_driver()
            
            # Go to Google
            self.driver.get("https://www.google.com")
            time.sleep(2)
            
            # Find search box
            search_box = self.wait.until(
                EC.presence_of_element_located((By.NAME, "q"))
            )
            
            # Search
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            time.sleep(2)
            
            # Click first result
            first_result = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//h3'))
            )
            first_result.click()
            
            logger.info("✅ Opened first search result")
            return True
            
        except Exception as e:
            logger.error(f"Google search failed: {e}")
            return False
    
    def fill_form(self, form_data: dict) -> bool:
        """Fill web form automatically."""
        try:
            logger.info("📝 Auto-filling form...")
            
            for field_name, value in form_data.items():
                try:
                    # Try by name
                    field = self.driver.find_element(By.NAME, field_name)
                    field.clear()
                    field.send_keys(value)
                    logger.info(f"✅ Filled {field_name}")
                except:
                    logger.warning(f"Could not find field: {field_name}")
            
            return True
            
        except Exception as e:
            logger.error(f"Form fill failed: {e}")
            return False
    
    def take_screenshot(self, filename: str = "screenshot.png") -> Optional[str]:
        """Take screenshot of current page."""
        try:
            if self.driver:
                filepath = os.path.join(os.path.expanduser("~/Pictures"), filename)
                self.driver.save_screenshot(filepath)
                logger.info(f"📸 Screenshot saved: {filepath}")
                return filepath
            return None
            
        except Exception as e:
            logger.error(f"Screenshot failed: {e}")
            return None
    
    def close_browser(self):
        """Close browser."""
        if self.driver:
            self.driver.quit()
            self.driver = None
            logger.info("✅ Browser closed")
    
    def __del__(self):
        """Cleanup on deletion."""
        self.close_browser()


# Singleton
_advanced_automation_instance: Optional[AdvancedAutomation] = None


def get_advanced_automation() -> AdvancedAutomation:
    """Get advanced automation singleton."""
    global _advanced_automation_instance
    
    if _advanced_automation_instance is None:
        _advanced_automation_instance = AdvancedAutomation()
    
    return _advanced_automation_instance
