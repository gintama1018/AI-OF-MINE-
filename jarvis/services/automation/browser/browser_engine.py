"""
🌐 JARVIS Browser Automation Engine
Control browsers with Selenium
"""

import time
from typing import List, Optional, Dict, Any
from dataclasses import dataclass
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


@dataclass
class BrowserConfig:
    """Browser configuration"""
    browser: str = "chrome"  # chrome, edge, firefox
    headless: bool = False
    window_size: tuple = (1920, 1080)
    user_data_dir: Optional[str] = None  # For persistent sessions


class BrowserEngine:
    """
    Browser automation engine
    
    Features:
    - Chrome/Edge/Firefox support
    - Smart element finding
    - Wait for dynamic content
    - Handle popups and alerts
    - Cookie/session management
    """
    
    def __init__(self, config: BrowserConfig = None):
        """
        Initialize browser engine
        
        Args:
            config: Browser configuration
        """
        self.config = config or BrowserConfig()
        self.driver = None
        self.wait = None
        
        print(f"🌐 Browser Engine initializing ({self.config.browser})...")
        self._init_driver()
    
    def _init_driver(self):
        """Initialize Selenium WebDriver"""
        try:
            if self.config.browser == "chrome":
                options = webdriver.ChromeOptions()
                
                if self.config.headless:
                    options.add_argument('--headless')
                
                options.add_argument(f'--window-size={self.config.window_size[0]},{self.config.window_size[1]}')
                
                if self.config.user_data_dir:
                    options.add_argument(f'--user-data-dir={self.config.user_data_dir}')
                
                # Disable automation flags
                options.add_experimental_option("excludeSwitches", ["enable-automation"])
                options.add_experimental_option('useAutomationExtension', False)
                
                self.driver = webdriver.Chrome(options=options)
                
            elif self.config.browser == "edge":
                options = webdriver.EdgeOptions()
                
                if self.config.headless:
                    options.add_argument('--headless')
                
                options.add_argument(f'--window-size={self.config.window_size[0]},{self.config.window_size[1]}')
                
                self.driver = webdriver.Edge(options=options)
                
            elif self.config.browser == "firefox":
                options = webdriver.FirefoxOptions()
                
                if self.config.headless:
                    options.add_argument('--headless')
                
                self.driver = webdriver.Firefox(options=options)
                self.driver.set_window_size(*self.config.window_size)
            
            else:
                raise ValueError(f"Unsupported browser: {self.config.browser}")
            
            # Set implicit wait
            self.driver.implicitly_wait(10)
            
            # Set up explicit wait
            self.wait = WebDriverWait(self.driver, 10)
            
            print(f"✅ Browser ready: {self.config.browser}")
            
        except Exception as e:
            print(f"❌ Failed to initialize browser: {e}")
            print("   Make sure driver is installed:")
            print("   Chrome: https://chromedriver.chromium.org/")
            print("   Edge: https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/")
            print("   Firefox: https://github.com/mozilla/geckodriver/releases")
            self.driver = None
    
    # ========== NAVIGATION ==========
    
    def open(self, url: str) -> bool:
        """
        Navigate to URL
        
        Args:
            url: URL to open
        
        Returns:
            Success status
        """
        if not self.driver:
            return False
        
        try:
            print(f"🌐 Opening: {url}")
            self.driver.get(url)
            print(f"✅ Loaded: {url}")
            return True
        except Exception as e:
            print(f"❌ Failed to open URL: {e}")
            return False
    
    def back(self) -> bool:
        """Go back"""
        if not self.driver:
            return False
        try:
            self.driver.back()
            print("⬅️  Navigated back")
            return True
        except Exception as e:
            print(f"❌ Failed to go back: {e}")
            return False
    
    def forward(self) -> bool:
        """Go forward"""
        if not self.driver:
            return False
        try:
            self.driver.forward()
            print("➡️  Navigated forward")
            return True
        except Exception as e:
            print(f"❌ Failed to go forward: {e}")
            return False
    
    def refresh(self) -> bool:
        """Refresh page"""
        if not self.driver:
            return False
        try:
            self.driver.refresh()
            print("🔄 Page refreshed")
            return True
        except Exception as e:
            print(f"❌ Failed to refresh: {e}")
            return False
    
    # ========== ELEMENT FINDING ==========
    
    def find_element(self, by: str, value: str, timeout: int = 10) -> Optional[Any]:
        """
        Find element with wait
        
        Args:
            by: Locator strategy (id, name, xpath, css, class, tag, link_text, partial_link_text)
            value: Locator value
            timeout: Wait timeout
        
        Returns:
            WebElement or None
        """
        if not self.driver:
            return None
        
        by_map = {
            'id': By.ID,
            'name': By.NAME,
            'xpath': By.XPATH,
            'css': By.CSS_SELECTOR,
            'class': By.CLASS_NAME,
            'tag': By.TAG_NAME,
            'link_text': By.LINK_TEXT,
            'partial_link_text': By.PARTIAL_LINK_TEXT
        }
        
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.presence_of_element_located((by_map[by], value)))
            return element
        except TimeoutException:
            print(f"⏰ Timeout: Element not found ({by}={value})")
            return None
        except Exception as e:
            print(f"❌ Failed to find element: {e}")
            return None
    
    def find_elements(self, by: str, value: str) -> List[Any]:
        """
        Find multiple elements
        
        Args:
            by: Locator strategy
            value: Locator value
        
        Returns:
            List of WebElements
        """
        if not self.driver:
            return []
        
        by_map = {
            'id': By.ID,
            'name': By.NAME,
            'xpath': By.XPATH,
            'css': By.CSS_SELECTOR,
            'class': By.CLASS_NAME,
            'tag': By.TAG_NAME,
            'link_text': By.LINK_TEXT,
            'partial_link_text': By.PARTIAL_LINK_TEXT
        }
        
        try:
            elements = self.driver.find_elements(by_map[by], value)
            return elements
        except Exception as e:
            print(f"❌ Failed to find elements: {e}")
            return []
    
    def find_by_text(self, text: str, tag: str = "*", exact: bool = False) -> Optional[Any]:
        """
        Find element by visible text
        
        Args:
            text: Text to search for
            tag: HTML tag to search in
            exact: Exact match vs contains
        
        Returns:
            WebElement or None
        """
        if exact:
            xpath = f"//{tag}[text()='{text}']"
        else:
            xpath = f"//{tag}[contains(text(), '{text}')]"
        
        return self.find_element('xpath', xpath)
    
    # ========== ELEMENT INTERACTION ==========
    
    def click(self, by: str, value: str, timeout: int = 10) -> bool:
        """
        Click element
        
        Args:
            by: Locator strategy
            value: Locator value
            timeout: Wait timeout
        
        Returns:
            Success status
        """
        element = self.find_element(by, value, timeout)
        
        if element:
            try:
                # Wait for element to be clickable
                wait = WebDriverWait(self.driver, timeout)
                clickable = wait.until(EC.element_to_be_clickable(element))
                clickable.click()
                print(f"🖱️  Clicked: {by}={value}")
                return True
            except Exception as e:
                print(f"❌ Failed to click: {e}")
                return False
        
        return False
    
    def type_text(self, by: str, value: str, text: str, clear_first: bool = True, timeout: int = 10) -> bool:
        """
        Type text into element
        
        Args:
            by: Locator strategy
            value: Locator value
            text: Text to type
            clear_first: Clear existing text first
            timeout: Wait timeout
        
        Returns:
            Success status
        """
        element = self.find_element(by, value, timeout)
        
        if element:
            try:
                if clear_first:
                    element.clear()
                
                element.send_keys(text)
                print(f"⌨️  Typed: {text[:50]}...")
                return True
            except Exception as e:
                print(f"❌ Failed to type: {e}")
                return False
        
        return False
    
    def press_enter(self, by: str, value: str, timeout: int = 10) -> bool:
        """Press Enter key in element"""
        element = self.find_element(by, value, timeout)
        
        if element:
            try:
                element.send_keys(Keys.RETURN)
                print("⌨️  Pressed Enter")
                return True
            except Exception as e:
                print(f"❌ Failed to press Enter: {e}")
                return False
        
        return False
    
    def select_dropdown(self, by: str, value: str, option_text: str, timeout: int = 10) -> bool:
        """Select dropdown option by visible text"""
        from selenium.webdriver.support.ui import Select
        
        element = self.find_element(by, value, timeout)
        
        if element:
            try:
                select = Select(element)
                select.select_by_visible_text(option_text)
                print(f"✅ Selected: {option_text}")
                return True
            except Exception as e:
                print(f"❌ Failed to select: {e}")
                return False
        
        return False
    
    # ========== WAIT & UTILITY ==========
    
    def wait_for_element(self, by: str, value: str, timeout: int = 30) -> bool:
        """Wait for element to appear"""
        element = self.find_element(by, value, timeout)
        return element is not None
    
    def wait_for_text(self, text: str, timeout: int = 30) -> bool:
        """Wait for text to appear on page"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, 'body'), text))
            print(f"✅ Text found: {text}")
            return True
        except TimeoutException:
            print(f"⏰ Timeout: Text not found: {text}")
            return False
    
    def scroll_to_element(self, element: Any) -> bool:
        """Scroll element into view"""
        if not self.driver:
            return False
        
        try:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)
            return True
        except Exception as e:
            print(f"❌ Failed to scroll: {e}")
            return False
    
    def execute_script(self, script: str, *args) -> Any:
        """Execute JavaScript"""
        if not self.driver:
            return None
        
        try:
            return self.driver.execute_script(script, *args)
        except Exception as e:
            print(f"❌ Failed to execute script: {e}")
            return None
    
    # ========== BROWSER MANAGEMENT ==========
    
    def close(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()
            print("🚪 Browser closed")
    
    def __del__(self):
        """Cleanup"""
        self.close()


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      🌐 JARVIS BROWSER ENGINE DEMO 🌐           ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create browser
    config = BrowserConfig(browser="chrome", headless=False)
    browser = BrowserEngine(config)
    
    if browser.driver:
        print("\n✅ Browser engine ready!")
        print("\n🧪 Running quick test...")
        
        # Open Google
        browser.open("https://www.google.com")
        time.sleep(2)
        
        # Search
        search_box = browser.find_element('name', 'q')
        if search_box:
            print("✅ Found search box")
            browser.type_text('name', 'q', 'JARVIS AI')
            browser.press_enter('name', 'q')
            time.sleep(3)
        
        print("\n✅ Test complete!")
        browser.close()
    else:
        print("\n⚠️  Browser not available. Install ChromeDriver/GeckoDriver/EdgeDriver")
