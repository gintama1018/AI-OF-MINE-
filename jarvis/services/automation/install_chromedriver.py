"""
🚗 ChromeDriver Installation Helper

Automatically installs and configures ChromeDriver for browser automation.
"""

import os
import sys
import subprocess
from pathlib import Path


def install_chromedriver():
    """Install ChromeDriver using webdriver-manager"""
    print("🚗 ChromeDriver Installation Helper")
    print("=" * 50)
    
    # Check if webdriver-manager is installed
    print("\n1️⃣ Checking webdriver-manager...")
    try:
        import webdriver_manager
        print("   ✅ webdriver-manager already installed")
    except ImportError:
        print("   📦 Installing webdriver-manager...")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", "webdriver-manager"
            ])
            print("   ✅ webdriver-manager installed")
        except Exception as e:
            print(f"   ❌ Failed to install webdriver-manager: {e}")
            print("\n   Manual installation:")
            print("   pip install webdriver-manager")
            return False
    
    # Install ChromeDriver
    print("\n2️⃣ Installing ChromeDriver...")
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        
        print("   🔍 Detecting Chrome version...")
        service = Service(ChromeDriverManager().install())
        print(f"   ✅ ChromeDriver installed at: {service.path}")
        
        # Test driver
        print("\n3️⃣ Testing ChromeDriver...")
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        
        driver = webdriver.Chrome(service=service, options=options)
        driver.get("https://www.google.com")
        print(f"   ✅ Test successful! Page title: {driver.title}")
        driver.quit()
        
        print("\n" + "=" * 50)
        print("✅ ChromeDriver installation complete!")
        print("\nYou can now use:")
        print("  - YouTube automation (play music)")
        print("  - WhatsApp automation (send messages)")
        print("  - Gmail automation (send emails)")
        print("  - Web browsing automation")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Installation failed: {e}")
        print("\n   Troubleshooting:")
        print("   1. Make sure Google Chrome is installed")
        print("   2. Update Chrome to latest version")
        print("   3. Try manual installation:")
        print("      - Download ChromeDriver from https://chromedriver.chromium.org/")
        print("      - Match your Chrome version")
        print("      - Add to system PATH")
        return False


def check_chrome_installed():
    """Check if Google Chrome is installed"""
    print("\n🔍 Checking for Google Chrome...")
    
    # Common Chrome paths on Windows
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print(f"   ✅ Chrome found at: {path}")
            return True
    
    print("   ❌ Chrome not found!")
    print("   Please install Chrome from: https://www.google.com/chrome/")
    return False


def test_browser_automation():
    """Test browser automation modules"""
    print("\n🧪 Testing browser automation modules...")
    
    try:
        # Test YouTube
        print("\n📺 Testing YouTube automation...")
        from browser.youtube import YouTubeAutomation
        yt = YouTubeAutomation()
        print("   ✅ YouTube module loaded")
        
        # Test WhatsApp
        print("\n💬 Testing WhatsApp automation...")
        from browser.whatsapp import WhatsAppAutomation
        wa = WhatsAppAutomation()
        print("   ✅ WhatsApp module loaded")
        
        # Test Gmail
        print("\n📧 Testing Gmail automation...")
        from browser.gmail import GmailAutomation
        gmail = GmailAutomation()
        print("   ✅ Gmail module loaded")
        
        print("\n✅ All browser modules ready!")
        return True
        
    except Exception as e:
        print(f"   ❌ Module test failed: {e}")
        return False


def main():
    """Main installation flow"""
    print("""
    ╔═══════════════════════════════════════════════╗
    ║  🚗 ChromeDriver Installation Helper          ║
    ║                                               ║
    ║  This will install ChromeDriver for:          ║
    ║  - YouTube automation                         ║
    ║  - WhatsApp automation                        ║
    ║  - Gmail automation                           ║
    ║  - Web browsing automation                    ║
    ╚═══════════════════════════════════════════════╝
    """)
    
    # Step 1: Check Chrome
    if not check_chrome_installed():
        print("\n❌ Cannot proceed without Chrome. Please install it first.")
        return
    
    # Step 2: Install ChromeDriver
    if not install_chromedriver():
        print("\n❌ Installation failed. See troubleshooting above.")
        return
    
    # Step 3: Test modules
    test_browser_automation()
    
    print("\n" + "=" * 50)
    print("✅ Setup complete! You can now use voice commands like:")
    print("   • 'Play lofi hip hop'")
    print("   • 'Message John on WhatsApp'")
    print("   • 'Send email to Sarah'")
    print("   • 'Open YouTube'")


if __name__ == "__main__":
    main()
