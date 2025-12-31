"""
📧 Gmail Automation Service
Send emails, read unread, search emails with Selenium automation.
"""

import logging
import time
from typing import Optional, List, Dict
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


class GmailAutomation:
    """Gmail automation with Selenium."""
    
    def __init__(self, driver=None):
        """Initialize Gmail automation."""
        logger.info("📧 Initializing Gmail Automation...")
        self.driver = driver
        self.wait = None
        if driver:
            self.wait = WebDriverWait(driver, 20)
        logger.info("✅ Gmail Automation initialized")
    
    def set_driver(self, driver):
        """Set the Selenium driver."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    def compose_and_send(self, to_email: str, subject: str, body: str) -> bool:
        """
        Compose and send an email via Gmail web interface.
        
        Args:
            to_email: Recipient email
            subject: Email subject
            body: Email body
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"📧 Composing email to {to_email}")
            
            if not self.driver:
                logger.error("No driver available")
                return False
            
            # Go to Gmail
            self.driver.get("https://mail.google.com")
            time.sleep(3)
            
            # Click Compose button
            logger.info("🖱️ Clicking Compose...")
            compose_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and contains(text(), "Compose")]'))
            )
            compose_btn.click()
            time.sleep(2)
            
            # Fill To field
            logger.info(f"📝 Entering recipient: {to_email}")
            to_field = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//input[@aria-label="To"]'))
            )
            to_field.send_keys(to_email)
            to_field.send_keys(Keys.TAB)
            
            # Fill Subject field
            logger.info(f"📝 Entering subject: {subject}")
            subject_field = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//input[@name="subjectbox"]'))
            )
            subject_field.send_keys(subject)
            
            # Fill Body field
            logger.info(f"📝 Entering body...")
            body_field = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//div[@aria-label="Message Body"]'))
            )
            body_field.send_keys(body)
            
            # Send email
            logger.info("📤 Sending email...")
            send_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and contains(text(), "Send")]'))
            )
            send_btn.click()
            
            logger.info("✅ Email sent successfully!")
            time.sleep(2)
            return True
            
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return False
    
    def read_unread_emails(self, count: int = 5) -> List[Dict]:
        """
        Read unread emails from inbox.
        
        Args:
            count: Number of emails to read
            
        Returns:
            List of email dictionaries with sender, subject, preview
        """
        try:
            logger.info(f"📬 Reading {count} unread emails...")
            
            if not self.driver:
                logger.error("No driver available")
                return []
            
            # Go to Gmail
            self.driver.get("https://mail.google.com/mail/u/0/#inbox")
            time.sleep(3)
            
            # Find unread emails
            unread_emails = []
            try:
                email_rows = self.driver.find_elements(By.XPATH, '//tr[contains(@class, "zA") and contains(@class, "zE")]')[:count]
                
                for idx, row in enumerate(email_rows):
                    try:
                        # Extract sender
                        sender = row.find_element(By.XPATH, './/span[@email]').get_attribute('email')
                        
                        # Extract subject
                        subject_elem = row.find_element(By.XPATH, './/span[contains(@class, "bog")]')
                        subject = subject_elem.text
                        
                        # Extract preview
                        preview_elem = row.find_element(By.XPATH, './/span[contains(@class, "y2")]')
                        preview = preview_elem.text
                        
                        unread_emails.append({
                            'sender': sender,
                            'subject': subject,
                            'preview': preview
                        })
                        
                        logger.info(f"📧 Email {idx+1}: From {sender} - {subject}")
                        
                    except Exception as e:
                        logger.warning(f"Could not parse email {idx+1}: {e}")
                        continue
                
            except Exception as e:
                logger.warning(f"Could not find unread emails: {e}")
            
            logger.info(f"✅ Found {len(unread_emails)} unread emails")
            return unread_emails
            
        except Exception as e:
            logger.error(f"Failed to read emails: {e}")
            return []
    
    def search_emails(self, query: str) -> bool:
        """
        Search emails by query.
        
        Args:
            query: Search query
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"🔍 Searching emails for: {query}")
            
            if not self.driver:
                logger.error("No driver available")
                return False
            
            # Go to Gmail
            self.driver.get("https://mail.google.com")
            time.sleep(3)
            
            # Find search box
            search_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//input[@aria-label="Search mail"]'))
            )
            
            # Type query
            search_box.clear()
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            
            logger.info(f"✅ Searched emails for: {query}")
            time.sleep(2)
            return True
            
        except Exception as e:
            logger.error(f"Failed to search emails: {e}")
            return False


# Singleton instance
_gmail_automation = None

def get_gmail_automation(driver=None):
    """Get singleton instance."""
    global _gmail_automation
    if _gmail_automation is None:
        _gmail_automation = GmailAutomation(driver)
    elif driver:
        _gmail_automation.set_driver(driver)
    return _gmail_automation
