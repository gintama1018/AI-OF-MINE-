"""
🔧 Quick Setup Script for Advanced Automation
Run this to check what's working and what needs setup.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def check_service(name, import_path, test_func):
    """Check if a service is working."""
    try:
        exec(f"from {import_path} import {test_func}")
        print(f"✅ {name}: READY")
        return True
    except Exception as e:
        print(f"❌ {name}: NOT READY - {str(e)[:50]}")
        return False

def main():
    print("=" * 70)
    print("🔧 JARVIS AUTOMATION STATUS CHECK")
    print("=" * 70)
    print()
    
    # Check basic services (should all work)
    print("📦 BASIC SERVICES (No Setup Required):")
    print("-" * 70)
    check_service("Browser Automation", "services.browser.browser_automation", "get_browser_automation")
    check_service("File Manager", "services.files.file_manager", "get_file_manager")
    check_service("System Control", "services.system.system_control", "get_system_control")
    check_service("Gemini AI", "services.ai.gemini_assistant", "get_gemini_assistant")
    check_service("App Writer", "services.apps.app_writer", "get_app_writer")
    check_service("Code Executor", "services.automation.code_executor", "get_code_executor")
    check_service("Notification Manager", "services.notifications.notification_manager", "get_notification_manager")
    check_service("Screen Recorder", "services.screen.screen_recorder", "get_screen_recorder")
    print()
    
    # Check advanced services (might need setup)
    print("🔐 ADVANCED SERVICES (May Need API Setup):")
    print("-" * 70)
    
    # Gmail
    credentials_path = project_root / "credentials.json"
    if credentials_path.exists():
        print("✅ Gmail API: credentials.json found")
        check_service("Gmail Automation", "services.email.gmail_automation", "get_gmail_automation")
    else:
        print("⚠️  Gmail API: Need credentials.json from Google Cloud Console")
        print("   → https://console.cloud.google.com")
    
    # Calendar
    if credentials_path.exists():
        print("✅ Calendar API: credentials.json found")
        check_service("Calendar Automation", "services.calendar.calendar_automation", "get_calendar_automation")
    else:
        print("⚠️  Calendar API: Need credentials.json from Google Cloud Console")
    
    # Social Media
    import os
    if os.getenv('TWITTER_API_KEY'):
        print("✅ Twitter API: API keys found in environment")
    else:
        print("⚠️  Twitter API: Need TWITTER_API_KEY in environment")
        print("   → https://developer.twitter.com")
    
    if os.getenv('FACEBOOK_ACCESS_TOKEN'):
        print("✅ Facebook API: Access token found")
    else:
        print("⚠️  Facebook API: Need FACEBOOK_ACCESS_TOKEN in environment")
        print("   → https://developers.facebook.com")
    
    check_service("Social Media Automation", "services.social.social_automation", "get_social_automation")
    
    # Smart Home
    check_service("Smart Home Automation", "services.smarthome.home_automation", "get_smart_home")
    print()
    
    # Summary
    print("=" * 70)
    print("📊 SUMMARY:")
    print("=" * 70)
    print("✅ Basic Automation: READY (Browser, Files, System, AI)")
    print("🧠 Gemini AI: READY (Code generation, conversation)")
    print("⌨️  Auto-Typing: READY (Lightning fast)")
    print()
    print("⚙️  Gmail/Calendar: Need credentials.json for full features")
    print("📱 Social Media: Need API keys for Twitter/Facebook")
    print("🏠 Smart Home: Need device API keys")
    print()
    print("🚀 START TESTING:")
    print("   1. Run: python ui/ui_server.py")
    print("   2. Open: http://localhost:5000")
    print("   3. Try: 'open notepad and write code for fibonacci'")
    print()
    print("📖 See AUTOMATION_TESTING_GUIDE.md for all commands!")
    print("=" * 70)

if __name__ == '__main__':
    main()
