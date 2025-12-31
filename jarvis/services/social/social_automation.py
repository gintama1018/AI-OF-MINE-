"""
📱 Social Media Automation
Post to Twitter, Facebook, Instagram with Selenium.
"""

import logging
import time
from typing import Optional
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


class SocialMediaAutomation:
    """Social media automation."""
    
    def __init__(self, driver=None):
        """Initialize social media automation."""
        logger.info("📱 Initializing Social Media Automation...")
        self.driver = driver
        self.wait = None
        if driver:
            self.wait = WebDriverWait(driver, 20)
        logger.info("✅ Social Media Automation initialized")
    
    def set_driver(self, driver):
        """Set the Selenium driver."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    def post_to_twitter(self, text: str) -> bool:
        """Post tweet to Twitter/X."""
        try:
            logger.info(f"🐦 Posting to Twitter: {text[:50]}...")
            
            if not self.driver:
                return False
            
            self.driver.get("https://twitter.com/compose/tweet")
            time.sleep(3)
            
            # Find tweet box
            tweet_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//div[@role="textbox"]'))
            )
            tweet_box.send_keys(text)
            time.sleep(1)
            
            # Click Tweet button
            tweet_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@data-testid="tweetButtonInline"]'))
            )
            tweet_btn.click()
            
            logger.info("✅ Posted to Twitter!")
            return True
            
        except Exception as e:
            logger.error(f"Failed to post to Twitter: {e}")
            return False
    
    def post_to_facebook(self, text: str) -> bool:
        """Post to Facebook."""
        try:
            logger.info(f"📘 Posting to Facebook: {text[:50]}...")
            
            if not self.driver:
                return False
            
            self.driver.get("https://www.facebook.com")
            time.sleep(3)
            
            # Click "What's on your mind?" box
            post_box = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and contains(@aria-label, "Create")]'))
            )
            post_box.click()
            time.sleep(2)
            
            # Type post
            text_area = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//div[@role="textbox"]'))
            )
            text_area.send_keys(text)
            time.sleep(1)
            
            # Click Post button
            post_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@aria-label="Post"]'))
            )
            post_btn.click()
            
            logger.info("✅ Posted to Facebook!")
            return True
            
        except Exception as e:
            logger.error(f"Failed to post to Facebook: {e}")
            return False
    
    def post_to_instagram(self, caption: str) -> bool:
        """Post caption to Instagram (story/post requires image)."""
        try:
            logger.info(f"📸 Opening Instagram for post: {caption[:50]}...")
            
            if not self.driver:
                return False
            
            self.driver.get("https://www.instagram.com")
            time.sleep(3)
            
            logger.info("✅ Instagram opened (manual posting required for images)")
            return True
            
        except Exception as e:
            logger.error(f"Failed to open Instagram: {e}")
            return False


# Singleton
_social_automation = None

def get_social_automation(driver=None):
    """Get singleton instance."""
    global _social_automation
    if _social_automation is None:
        _social_automation = SocialMediaAutomation(driver)
    elif driver:
        _social_automation.set_driver(driver)
    return _social_automation
