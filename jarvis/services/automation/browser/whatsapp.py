"""
💬 JARVIS WhatsApp Web Automation
Send messages, manage chats, automate WhatsApp
"""

import time
from typing import Optional, List
from selenium.webdriver.common.keys import Keys
from .browser_engine import BrowserEngine, BrowserConfig


class WhatsAppAutomation:
    """
    WhatsApp Web Automation
    
    Features:
    - Send text messages
    - Send media files
    - Search contacts
    - Read messages
    - Group management
    """
    
    def __init__(self, browser: Optional[BrowserEngine] = None, headless: bool = False):
        """
        Initialize WhatsApp automation
        
        Args:
            browser: Existing browser instance (None to create new)
            headless: Run in headless mode (NOT recommended for WhatsApp)
        """
        if browser:
            self.browser = browser
            self.own_browser = False
        else:
            # WhatsApp Web needs user profile for persistent login
            config = BrowserConfig(
                browser="chrome",
                headless=headless,
                # Store session data to avoid repeated QR scanning
                user_data_dir=r"C:\Users\hp\whatsapp_session"
            )
            self.browser = BrowserEngine(config)
            self.own_browser = True
        
        self.is_logged_in = False
        
        print("💬 WhatsApp Automation initialized")
    
    def open_whatsapp(self) -> bool:
        """
        Open WhatsApp Web
        
        Returns:
            Success status
        """
        print("💬 Opening WhatsApp Web...")
        
        success = self.browser.open("https://web.whatsapp.com")
        
        if success:
            time.sleep(3)  # Wait for page load
            print("✅ WhatsApp Web opened")
        
        return success
    
    def wait_for_login(self, timeout: int = 60) -> bool:
        """
        Wait for user to scan QR code
        
        Args:
            timeout: Max wait time in seconds
        
        Returns:
            Success status
        """
        print(f"📱 Waiting for QR code scan (timeout: {timeout}s)...")
        print("👉 Please scan the QR code with your phone")
        
        try:
            # Wait for chat list to appear (indicates successful login)
            chat_list = self.browser.wait_for_element(
                'css',
                'div[data-testid="chat-list"]',
                timeout=timeout
            )
            
            if chat_list:
                self.is_logged_in = True
                print("✅ Login successful!")
                return True
            else:
                print("❌ Login failed (timeout)")
                return False
                
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return False
    
    def search_contact(self, name: str) -> bool:
        """
        Search for contact/group
        
        Args:
            name: Contact name
        
        Returns:
            Success status
        """
        if not self.is_logged_in:
            print("❌ Not logged in")
            return False
        
        print(f"🔍 Searching for: {name}")
        
        try:
            # Find search box
            search_box = self.browser.find_element(
                'css',
                'div[data-testid="chat-list-search"]',
                timeout=10
            )
            
            if search_box:
                # Click to focus
                search_box.click()
                time.sleep(0.5)
                
                # Find input within search
                search_input = self.browser.find_element(
                    'css',
                    'div[contenteditable="true"][data-tab="3"]',
                    timeout=5
                )
                
                if search_input:
                    # Clear and type
                    search_input.clear()
                    search_input.send_keys(name)
                    time.sleep(1)
                    
                    print(f"✅ Search complete")
                    return True
                else:
                    print("❌ Search input not found")
                    return False
            else:
                print("❌ Search box not found")
                return False
                
        except Exception as e:
            print(f"❌ Search failed: {e}")
            return False
    
    def select_contact(self, name: str) -> bool:
        """
        Select contact from search results
        
        Args:
            name: Contact name
        
        Returns:
            Success status
        """
        print(f"👤 Selecting contact: {name}")
        
        try:
            # Search first
            if not self.search_contact(name):
                return False
            
            # Wait for results
            time.sleep(1)
            
            # Click first result
            first_result = self.browser.find_element(
                'css',
                'div[data-testid="cell-frame-container"]',
                timeout=5
            )
            
            if first_result:
                first_result.click()
                time.sleep(1)
                print(f"✅ Contact selected")
                return True
            else:
                print(f"❌ Contact '{name}' not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to select contact: {e}")
            return False
    
    def type_message(self, message: str) -> bool:
        """
        Type message in chat box
        
        Args:
            message: Message text
        
        Returns:
            Success status
        """
        print(f"⌨️  Typing message...")
        
        try:
            # Find message input box
            message_box = self.browser.find_element(
                'css',
                'div[contenteditable="true"][data-tab="10"]',
                timeout=10
            )
            
            if message_box:
                message_box.click()
                time.sleep(0.3)
                
                # Type message
                message_box.send_keys(message)
                time.sleep(0.5)
                
                print(f"✅ Message typed")
                return True
            else:
                print("❌ Message box not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to type message: {e}")
            return False
    
    def send_message(self) -> bool:
        """
        Send the typed message
        
        Returns:
            Success status
        """
        print(f"📤 Sending message...")
        
        try:
            # Find send button
            send_button = self.browser.find_element(
                'css',
                'button[data-testid="compose-btn-send"]',
                timeout=5
            )
            
            if send_button:
                send_button.click()
                time.sleep(0.5)
                print(f"✅ Message sent!")
                return True
            else:
                # Alternative: press Enter
                import pyautogui
                pyautogui.press('enter')
                print(f"✅ Message sent (keyboard)!")
                return True
                
        except Exception as e:
            print(f"❌ Failed to send message: {e}")
            return False
    
    def send_message_to(self, contact: str, message: str) -> bool:
        """
        Convenience method: Send message to contact
        
        Args:
            contact: Contact name
            message: Message text
        
        Returns:
            Success status
        """
        print(f"💬 Sending message to {contact}...")
        
        # Select contact
        if not self.select_contact(contact):
            return False
        
        # Type message
        if not self.type_message(message):
            return False
        
        # Send
        return self.send_message()
    
    def send_file(self, file_path: str) -> bool:
        """
        Send file/media
        
        Args:
            file_path: Absolute path to file
        
        Returns:
            Success status
        """
        print(f"📎 Sending file: {file_path}")
        
        try:
            # Click attach button
            attach_button = self.browser.find_element(
                'css',
                'div[data-testid="attach-menu-btn"]',
                timeout=5
            )
            
            if attach_button:
                attach_button.click()
                time.sleep(0.5)
                
                # Click document option
                doc_button = self.browser.find_element(
                    'css',
                    'input[type="file"][accept="*"]',
                    timeout=5
                )
                
                if doc_button:
                    # Send file path to file input
                    doc_button.send_keys(file_path)
                    time.sleep(2)
                    
                    # Find and click send button in file preview
                    send_button = self.browser.find_element(
                        'css',
                        'span[data-testid="send"]',
                        timeout=5
                    )
                    
                    if send_button:
                        send_button.click()
                        print(f"✅ File sent!")
                        return True
                    else:
                        print("❌ Send button not found")
                        return False
                else:
                    print("❌ File input not found")
                    return False
            else:
                print("❌ Attach button not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to send file: {e}")
            return False
    
    def get_unread_count(self) -> int:
        """
        Get count of unread messages
        
        Returns:
            Number of unread chats
        """
        try:
            # Find all unread badges
            unread_badges = self.browser.find_elements(
                'css',
                'div[data-testid="unread-count"]'
            )
            
            count = len(unread_badges)
            print(f"📬 Unread chats: {count}")
            return count
            
        except Exception as e:
            print(f"❌ Failed to get unread count: {e}")
            return 0
    
    def read_last_message(self) -> Optional[str]:
        """
        Read last message from current chat
        
        Returns:
            Message text or None
        """
        print("📖 Reading last message...")
        
        try:
            # Find all messages
            messages = self.browser.find_elements(
                'css',
                'div[data-testid="msg-container"]'
            )
            
            if messages:
                # Get last message
                last_msg = messages[-1]
                
                # Find text within message
                text_elem = last_msg.find_element('css', 'span.selectable-text')
                
                if text_elem:
                    text = text_elem.text
                    print(f"💬 Last message: {text}")
                    return text
                else:
                    print("❌ Message text not found")
                    return None
            else:
                print("❌ No messages found")
                return None
                
        except Exception as e:
            print(f"❌ Failed to read message: {e}")
            return None
    
    def close(self):
        """Close browser (if we own it)"""
        if self.own_browser and self.browser:
            self.browser.close()
            print("🚪 WhatsApp automation closed")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     💬 JARVIS WHATSAPP AUTOMATION DEMO 💬       ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create WhatsApp automation
    whatsapp = WhatsAppAutomation(headless=False)
    
    if whatsapp.browser.driver:
        print("\n✅ WhatsApp automation ready!")
        
        # Open WhatsApp Web
        whatsapp.open_whatsapp()
        
        # Wait for login
        print("\n📱 Please scan QR code with your phone...")
        logged_in = whatsapp.wait_for_login(timeout=60)
        
        if logged_in:
            print("\n✅ Login successful!")
            
            # Example: Send message
            print("\n🧪 Testing: Sending message...")
            print("⚠️  To test, uncomment the line below and add a contact name")
            
            # whatsapp.send_message_to("Contact Name", "Hello from JARVIS! 🤖")
            
            print("\n✅ Test complete!")
            
            # Keep browser open
            input("\nPress Enter to close...")
        else:
            print("\n❌ Login failed")
        
        whatsapp.close()
    else:
        print("\n⚠️  Browser not available")
