"""
📧 JARVIS Gmail Automation
Read, send, manage emails via Gmail web interface
"""

import time
from typing import Optional, List, Dict
from selenium.webdriver.common.keys import Keys
from .browser_engine import BrowserEngine, BrowserConfig


class GmailAutomation:
    """
    Gmail Web Automation
    
    Features:
    - Read emails
    - Send emails
    - Search emails
    - Manage labels
    - Archive/delete
    - Check unread count
    """
    
    def __init__(self, browser: Optional[BrowserEngine] = None, headless: bool = False):
        """
        Initialize Gmail automation
        
        Args:
            browser: Existing browser instance
            headless: Run in headless mode
        """
        if browser:
            self.browser = browser
            self.own_browser = False
        else:
            # Use persistent profile for Gmail login
            config = BrowserConfig(
                browser="chrome",
                headless=headless,
                user_data_dir=r"C:\Users\hp\gmail_session"
            )
            self.browser = BrowserEngine(config)
            self.own_browser = True
        
        self.is_logged_in = False
        
        print("📧 Gmail Automation initialized")
    
    def open_gmail(self) -> bool:
        """Open Gmail"""
        print("📧 Opening Gmail...")
        
        success = self.browser.open("https://mail.google.com")
        
        if success:
            time.sleep(3)
            print("✅ Gmail opened")
        
        return success
    
    def wait_for_login(self, timeout: int = 60) -> bool:
        """
        Wait for user login
        
        Args:
            timeout: Max wait time
        
        Returns:
            Success status
        """
        print(f"🔐 Waiting for login (timeout: {timeout}s)...")
        
        try:
            # Wait for inbox to appear
            inbox = self.browser.wait_for_element(
                'css',
                'div[role="main"]',
                timeout=timeout
            )
            
            if inbox:
                self.is_logged_in = True
                print("✅ Login successful!")
                return True
            else:
                print("❌ Login failed")
                return False
                
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return False
    
    def get_unread_count(self) -> int:
        """
        Get count of unread emails
        
        Returns:
            Number of unread emails
        """
        try:
            # Find unread count in sidebar
            unread_elem = self.browser.find_element(
                'xpath',
                '//span[contains(@class, "bsU")]/text()',
                timeout=5
            )
            
            if unread_elem:
                count = int(unread_elem.text)
                print(f"📬 Unread emails: {count}")
                return count
            else:
                # Alternative: count unread in inbox
                unread_rows = self.browser.find_elements(
                    'css',
                    'tr.zE'  # Unread row class
                )
                count = len(unread_rows)
                print(f"📬 Unread emails: {count}")
                return count
                
        except Exception as e:
            print(f"⚠️  Failed to get unread count: {e}")
            return 0
    
    def compose_email(self) -> bool:
        """Open compose window"""
        print("✍️  Opening compose...")
        
        try:
            # Click compose button
            compose_btn = self.browser.find_element(
                'css',
                'div[gh="cm"]',
                timeout=10
            )
            
            if compose_btn:
                compose_btn.click()
                time.sleep(1)
                print("✅ Compose window opened")
                return True
            else:
                print("❌ Compose button not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to open compose: {e}")
            return False
    
    def fill_recipient(self, email: str) -> bool:
        """
        Fill recipient email
        
        Args:
            email: Recipient email address
        
        Returns:
            Success status
        """
        print(f"📮 Adding recipient: {email}")
        
        try:
            # Find To field
            to_field = self.browser.find_element(
                'css',
                'input[name="to"]',
                timeout=5
            )
            
            if to_field:
                to_field.click()
                to_field.send_keys(email)
                to_field.send_keys(Keys.TAB)
                time.sleep(0.5)
                print("✅ Recipient added")
                return True
            else:
                print("❌ To field not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to add recipient: {e}")
            return False
    
    def fill_subject(self, subject: str) -> bool:
        """
        Fill email subject
        
        Args:
            subject: Email subject
        
        Returns:
            Success status
        """
        print(f"📋 Adding subject: {subject}")
        
        try:
            # Find subject field
            subject_field = self.browser.find_element(
                'css',
                'input[name="subjectbox"]',
                timeout=5
            )
            
            if subject_field:
                subject_field.click()
                subject_field.send_keys(subject)
                time.sleep(0.3)
                print("✅ Subject added")
                return True
            else:
                print("❌ Subject field not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to add subject: {e}")
            return False
    
    def fill_body(self, body: str) -> bool:
        """
        Fill email body
        
        Args:
            body: Email body text
        
        Returns:
            Success status
        """
        print(f"📝 Adding body text...")
        
        try:
            # Find body field
            body_field = self.browser.find_element(
                'css',
                'div[aria-label="Message Body"]',
                timeout=5
            )
            
            if body_field:
                body_field.click()
                body_field.send_keys(body)
                time.sleep(0.3)
                print("✅ Body added")
                return True
            else:
                print("❌ Body field not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to add body: {e}")
            return False
    
    def send_email(self) -> bool:
        """Send the composed email"""
        print(f"📤 Sending email...")
        
        try:
            # Find send button
            send_btn = self.browser.find_element(
                'css',
                'div[aria-label="Send ‪(Ctrl-Enter)‬"]',
                timeout=5
            )
            
            if send_btn:
                send_btn.click()
                time.sleep(2)
                print("✅ Email sent!")
                return True
            else:
                # Alternative: Ctrl+Enter
                import pyautogui
                pyautogui.hotkey('ctrl', 'enter')
                print("✅ Email sent (keyboard)!")
                return True
                
        except Exception as e:
            print(f"❌ Failed to send email: {e}")
            return False
    
    def send_email_to(
        self,
        recipient: str,
        subject: str,
        body: str
    ) -> bool:
        """
        Convenience method: Compose and send email
        
        Args:
            recipient: Email address
            subject: Email subject
            body: Email body
        
        Returns:
            Success status
        """
        print(f"📧 Sending email to {recipient}...")
        
        # Open compose
        if not self.compose_email():
            return False
        
        # Fill fields
        if not self.fill_recipient(recipient):
            return False
        
        if not self.fill_subject(subject):
            return False
        
        if not self.fill_body(body):
            return False
        
        # Send
        return self.send_email()
    
    def search_emails(self, query: str) -> bool:
        """
        Search emails
        
        Args:
            query: Search query
        
        Returns:
            Success status
        """
        print(f"🔍 Searching emails: {query}")
        
        try:
            # Find search box
            search_box = self.browser.find_element(
                'css',
                'input[aria-label="Search mail"]',
                timeout=10
            )
            
            if search_box:
                search_box.click()
                search_box.clear()
                search_box.send_keys(query)
                search_box.send_keys(Keys.ENTER)
                time.sleep(2)
                print("✅ Search results loaded")
                return True
            else:
                print("❌ Search box not found")
                return False
                
        except Exception as e:
            print(f"❌ Search failed: {e}")
            return False
    
    def open_first_email(self) -> bool:
        """Open first email in list"""
        print("📖 Opening first email...")
        
        try:
            # Find first email row
            first_email = self.browser.find_element(
                'css',
                'tr.zA',
                timeout=5
            )
            
            if first_email:
                first_email.click()
                time.sleep(2)
                print("✅ Email opened")
                return True
            else:
                print("❌ No emails found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to open email: {e}")
            return False
    
    def read_email_subject(self) -> Optional[str]:
        """
        Read current email subject
        
        Returns:
            Subject text or None
        """
        try:
            subject_elem = self.browser.find_element(
                'css',
                'h2.hP',
                timeout=5
            )
            
            if subject_elem:
                subject = subject_elem.text
                print(f"📋 Subject: {subject}")
                return subject
            else:
                print("❌ Subject not found")
                return None
                
        except Exception as e:
            print(f"❌ Failed to read subject: {e}")
            return None
    
    def read_email_body(self) -> Optional[str]:
        """
        Read current email body
        
        Returns:
            Body text or None
        """
        try:
            body_elem = self.browser.find_element(
                'css',
                'div.a3s',
                timeout=5
            )
            
            if body_elem:
                body = body_elem.text
                print(f"📧 Body preview: {body[:100]}...")
                return body
            else:
                print("❌ Body not found")
                return None
                
        except Exception as e:
            print(f"❌ Failed to read body: {e}")
            return None
    
    def archive_email(self) -> bool:
        """Archive current email"""
        print("🗃️  Archiving email...")
        
        try:
            # Find archive button
            archive_btn = self.browser.find_element(
                'css',
                'div[aria-label="Archive"]',
                timeout=5
            )
            
            if archive_btn:
                archive_btn.click()
                time.sleep(1)
                print("✅ Email archived")
                return True
            else:
                # Alternative: keyboard shortcut
                import pyautogui
                pyautogui.press('e')
                print("✅ Email archived (keyboard)")
                return True
                
        except Exception as e:
            print(f"❌ Failed to archive: {e}")
            return False
    
    def delete_email(self) -> bool:
        """Delete current email"""
        print("🗑️  Deleting email...")
        
        try:
            # Find delete button
            delete_btn = self.browser.find_element(
                'css',
                'div[aria-label="Delete"]',
                timeout=5
            )
            
            if delete_btn:
                delete_btn.click()
                time.sleep(1)
                print("✅ Email deleted")
                return True
            else:
                # Alternative: keyboard shortcut
                import pyautogui
                pyautogui.press('#')
                print("✅ Email deleted (keyboard)")
                return True
                
        except Exception as e:
            print(f"❌ Failed to delete: {e}")
            return False
    
    def close(self):
        """Close browser"""
        if self.own_browser and self.browser:
            self.browser.close()
            print("🚪 Gmail automation closed")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║       📧 JARVIS GMAIL AUTOMATION DEMO 📧        ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create Gmail automation
    gmail = GmailAutomation(headless=False)
    
    if gmail.browser.driver:
        print("\n✅ Gmail automation ready!")
        
        # Open Gmail
        gmail.open_gmail()
        
        # Wait for login
        print("\n🔐 Please login to Gmail...")
        logged_in = gmail.wait_for_login(timeout=60)
        
        if logged_in:
            print("\n✅ Login successful!")
            
            # Get unread count
            unread = gmail.get_unread_count()
            
            # Example: Send email
            print("\n🧪 Testing: Sending email...")
            print("⚠️  To test, uncomment the line below and add recipient")
            
            # gmail.send_email_to(
            #     "recipient@example.com",
            #     "Test from JARVIS",
            #     "Hello! This is a test email from JARVIS AI assistant."
            # )
            
            print("\n✅ Test complete!")
            
            # Keep browser open
            input("\nPress Enter to close...")
        else:
            print("\n❌ Login failed")
        
        gmail.close()
    else:
        print("\n⚠️  Browser not available")
