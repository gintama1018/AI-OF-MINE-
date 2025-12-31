"""
🎵 JARVIS YouTube Automation
Search, play, control YouTube videos
"""

import time
from typing import Optional
from .browser_engine import BrowserEngine, BrowserConfig


class YouTubeAutomation:
    """
    YouTube Web Automation
    
    Features:
    - Search for videos/songs
    - Play/pause/skip
    - Volume control
    - Playlist management
    - Like/subscribe
    """
    
    def __init__(self, browser: Optional[BrowserEngine] = None, headless: bool = False):
        """
        Initialize YouTube automation
        
        Args:
            browser: Existing browser instance (None to create new)
            headless: Run in headless mode
        """
        if browser:
            self.browser = browser
            self.own_browser = False
        else:
            config = BrowserConfig(browser="chrome", headless=headless)
            self.browser = BrowserEngine(config)
            self.own_browser = True
        
        self.is_open = False
        
        print("🎵 YouTube Automation initialized")
    
    def open_youtube(self) -> bool:
        """
        Open YouTube homepage
        
        Returns:
            Success status
        """
        print("🎵 Opening YouTube...")
        
        success = self.browser.open("https://www.youtube.com")
        
        if success:
            self.is_open = True
            time.sleep(2)  # Wait for page load
            print("✅ YouTube opened")
        
        return success
    
    def search(self, query: str) -> bool:
        """
        Search for video/song
        
        Args:
            query: Search query
        
        Returns:
            Success status
        """
        if not self.is_open:
            self.open_youtube()
        
        print(f"🔍 Searching YouTube for: {query}")
        
        try:
            # Find search box
            search_box = self.browser.find_element('name', 'search_query', timeout=10)
            
            if search_box:
                # Type and submit
                search_box.clear()
                search_box.send_keys(query)
                time.sleep(0.5)
                
                # Click search button or press Enter
                self.browser.press_enter('name', 'search_query')
                
                # Wait for results
                time.sleep(3)
                
                print(f"✅ Search results loaded")
                return True
            else:
                print("❌ Search box not found")
                return False
                
        except Exception as e:
            print(f"❌ Search failed: {e}")
            return False
    
    def play_first_result(self) -> bool:
        """
        Click on first video in search results
        
        Returns:
            Success status
        """
        print("▶️  Playing first result...")
        
        try:
            # Wait for video thumbnails to load
            time.sleep(2)
            
            # Find first video link
            # YouTube uses dynamic IDs, so we use CSS selector
            video_link = self.browser.find_element(
                'css',
                'ytd-video-renderer a#video-title',
                timeout=10
            )
            
            if video_link:
                # Get video title
                title = video_link.get_attribute('title')
                print(f"🎬 Playing: {title}")
                
                video_link.click()
                time.sleep(3)
                
                print(f"✅ Video playing")
                return True
            else:
                print("❌ No videos found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to play video: {e}")
            return False
    
    def play_video_by_index(self, index: int = 0) -> bool:
        """
        Play video at specific index in search results
        
        Args:
            index: Video index (0-based)
        
        Returns:
            Success status
        """
        print(f"▶️  Playing video #{index + 1}...")
        
        try:
            # Find all video links
            video_links = self.browser.find_elements('css', 'ytd-video-renderer a#video-title')
            
            if len(video_links) > index:
                title = video_links[index].get_attribute('title')
                print(f"🎬 Playing: {title}")
                
                video_links[index].click()
                time.sleep(3)
                
                print(f"✅ Video playing")
                return True
            else:
                print(f"❌ Video #{index + 1} not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to play video: {e}")
            return False
    
    def pause(self) -> bool:
        """
        Pause/play video (toggle)
        
        Returns:
            Success status
        """
        try:
            # Find video player
            video = self.browser.find_element('css', 'video', timeout=5)
            
            if video:
                # Click on video to pause/play
                video.click()
                print("⏸️  Toggled pause/play")
                return True
            else:
                # Alternative: use keyboard shortcut
                import pyautogui
                pyautogui.press('k')  # YouTube keyboard shortcut for pause/play
                print("⏸️  Toggled pause/play (keyboard)")
                return True
                
        except Exception as e:
            print(f"❌ Failed to pause: {e}")
            return False
    
    def mute(self) -> bool:
        """
        Mute/unmute video (toggle)
        
        Returns:
            Success status
        """
        try:
            import pyautogui
            pyautogui.press('m')  # YouTube keyboard shortcut for mute
            print("🔇 Toggled mute")
            return True
        except Exception as e:
            print(f"❌ Failed to mute: {e}")
            return False
    
    def volume_up(self) -> bool:
        """Increase volume"""
        try:
            import pyautogui
            pyautogui.press('up')  # YouTube shortcut
            print("🔊 Volume up")
            return True
        except Exception as e:
            print(f"❌ Failed to increase volume: {e}")
            return False
    
    def volume_down(self) -> bool:
        """Decrease volume"""
        try:
            import pyautogui
            pyautogui.press('down')  # YouTube shortcut
            print("🔉 Volume down")
            return True
        except Exception as e:
            print(f"❌ Failed to decrease volume: {e}")
            return False
    
    def skip_forward(self, seconds: int = 10) -> bool:
        """
        Skip forward in video
        
        Args:
            seconds: Seconds to skip (default 10)
        
        Returns:
            Success status
        """
        try:
            import pyautogui
            
            # YouTube shortcuts: L = 10s forward, Right arrow = 5s forward
            if seconds == 10:
                pyautogui.press('l')
            elif seconds == 5:
                pyautogui.press('right')
            else:
                # Multiple presses for custom duration
                for _ in range(seconds // 5):
                    pyautogui.press('right')
            
            print(f"⏩ Skipped forward {seconds}s")
            return True
        except Exception as e:
            print(f"❌ Failed to skip: {e}")
            return False
    
    def skip_backward(self, seconds: int = 10) -> bool:
        """
        Skip backward in video
        
        Args:
            seconds: Seconds to skip (default 10)
        
        Returns:
            Success status
        """
        try:
            import pyautogui
            
            # YouTube shortcuts: J = 10s backward, Left arrow = 5s backward
            if seconds == 10:
                pyautogui.press('j')
            elif seconds == 5:
                pyautogui.press('left')
            else:
                # Multiple presses for custom duration
                for _ in range(seconds // 5):
                    pyautogui.press('left')
            
            print(f"⏪ Skipped backward {seconds}s")
            return True
        except Exception as e:
            print(f"❌ Failed to skip: {e}")
            return False
    
    def fullscreen(self) -> bool:
        """Toggle fullscreen"""
        try:
            import pyautogui
            pyautogui.press('f')  # YouTube shortcut
            print("🖥️  Toggled fullscreen")
            return True
        except Exception as e:
            print(f"❌ Failed to toggle fullscreen: {e}")
            return False
    
    def like_video(self) -> bool:
        """Like current video"""
        print("👍 Liking video...")
        
        try:
            # Find like button
            like_button = self.browser.find_element(
                'xpath',
                '//button[@aria-label="like this video along with 0 other people" or contains(@aria-label, "like this video")]',
                timeout=5
            )
            
            if like_button:
                like_button.click()
                print("✅ Video liked")
                return True
            else:
                print("❌ Like button not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to like: {e}")
            return False
    
    def subscribe(self) -> bool:
        """Subscribe to channel"""
        print("🔔 Subscribing to channel...")
        
        try:
            # Find subscribe button
            subscribe_button = self.browser.find_element(
                'xpath',
                '//button[contains(@aria-label, "Subscribe")]',
                timeout=5
            )
            
            if subscribe_button:
                subscribe_button.click()
                print("✅ Subscribed to channel")
                return True
            else:
                print("❌ Subscribe button not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to subscribe: {e}")
            return False
    
    def play_song(self, song_name: str, autoplay: bool = True) -> bool:
        """
        Convenience method: Search and play song
        
        Args:
            song_name: Song name to search
            autoplay: Automatically play first result
        
        Returns:
            Success status
        """
        print(f"🎵 Playing song: {song_name}")
        
        # Open YouTube if not open
        if not self.is_open:
            if not self.open_youtube():
                return False
        
        # Search
        if not self.search(song_name):
            return False
        
        # Play first result
        if autoplay:
            return self.play_first_result()
        
        return True
    
    def close(self):
        """Close browser (if we own it)"""
        if self.own_browser and self.browser:
            self.browser.close()
            print("🚪 YouTube automation closed")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      🎵 JARVIS YOUTUBE AUTOMATION DEMO 🎵       ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create YouTube automation
    youtube = YouTubeAutomation(headless=False)
    
    if youtube.browser.driver:
        print("\n✅ YouTube automation ready!")
        
        # Example: Play a song
        print("\n🧪 Testing: Playing a song...")
        youtube.play_song("Lofi hip hop", autoplay=True)
        
        print("\n⏳ Video playing for 10 seconds...")
        time.sleep(10)
        
        # Test controls
        print("\n🎮 Testing controls...")
        youtube.pause()
        time.sleep(2)
        youtube.pause()
        time.sleep(2)
        youtube.volume_up()
        
        print("\n✅ Test complete!")
        
        # Keep browser open for a bit
        time.sleep(5)
        youtube.close()
    else:
        print("\n⚠️  Browser not available")
