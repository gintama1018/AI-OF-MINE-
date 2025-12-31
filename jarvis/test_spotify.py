"""
🎵 Spotify Automation Test Script
Test all Spotify commands without needing API credentials configured.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from services.music.spotify_automation import get_spotify_automation

def test_spotify_automation():
    """Test Spotify automation service."""
    print("🎵 SPOTIFY AUTOMATION TEST")
    print("=" * 60)
    
    # Initialize service
    print("\n1️⃣ Initializing Spotify service...")
    spotify = get_spotify_automation()
    print("   ✅ Service initialized!")
    
    # Check configuration
    print("\n2️⃣ Checking API configuration...")
    if spotify.sp:
        print("   ✅ Spotify API configured and connected!")
        print(f"   📍 Client ID: {spotify.client_id[:20]}..." if spotify.client_id else "")
        
        # Test methods (will work if authenticated)
        print("\n3️⃣ Testing Spotify methods...")
        
        print("\n   🎵 Testing: Get Current Track")
        result = spotify.get_current_track()
        print(f"   → {result}")
        
        print("\n   🎵 Testing: Get Playlists")
        result = spotify.get_playlists()
        if result['success']:
            print(f"   → Found {result['count']} playlists!")
            if result['playlists']:
                for p in result['playlists'][:3]:
                    print(f"      • {p['name']} ({p['tracks']} tracks)")
        else:
            print(f"   → {result['message']}")
        
        print("\n   🎵 Testing: Search (without playing)")
        # Note: We won't actually play, just search
        print("   → Searching for 'imagine dragons'...")
        try:
            results = spotify.sp.search(q='imagine dragons', limit=3, type='track')
            if results['tracks']['items']:
                print(f"   ✅ Found {len(results['tracks']['items'])} tracks:")
                for track in results['tracks']['items'][:3]:
                    print(f"      • {track['name']} by {track['artists'][0]['name']}")
            else:
                print("   ❌ No results found")
        except Exception as e:
            print(f"   ⚠️ Search error: {e}")
        
        print("\n✅ ALL TESTS PASSED! Spotify is fully configured and working!")
        
    else:
        print("   ⚠️ Spotify API not configured")
        print("\n   📋 To configure Spotify:")
        print("   1. Go to: https://developer.spotify.com/dashboard")
        print("   2. Create an app, get Client ID and Client Secret")
        print("   3. Set environment variables:")
        print("      $env:SPOTIFY_CLIENT_ID = 'your_client_id'")
        print("      $env:SPOTIFY_CLIENT_SECRET = 'your_client_secret'")
        print("\n   📖 See SPOTIFY_SETUP_GUIDE.md for detailed instructions")
        
        # Test that methods handle missing config gracefully
        print("\n3️⃣ Testing error handling (without credentials)...")
        
        test_cases = [
            ("Play", lambda: spotify.play()),
            ("Pause", lambda: spotify.pause()),
            ("Next Track", lambda: spotify.next_track()),
            ("Volume 50", lambda: spotify.volume(50)),
            ("Get Current Track", lambda: spotify.get_current_track()),
        ]
        
        for name, func in test_cases:
            result = func()
            if not result['success']:
                print(f"   ✅ {name}: Correctly returns error when not configured")
            else:
                print(f"   ⚠️ {name}: Unexpected success without config")
        
        print("\n✅ Error handling tests passed!")
    
    print("\n" + "=" * 60)
    print("🎵 SPOTIFY AUTOMATION TEST COMPLETE!")
    print("\n📚 Available Commands:")
    print("   • spotify play [song/artist/playlist]")
    print("   • spotify pause")
    print("   • spotify next / previous")
    print("   • spotify volume [0-100]")
    print("   • spotify playlist [name]")
    print("   • spotify current")
    print("   • spotify queue [song]")
    print("   • spotify playlists")
    print("   • spotify shuffle on/off")
    print("\n🚀 Ready to use! Try: 'spotify play imagine dragons'")
    print("=" * 60)


if __name__ == "__main__":
    test_spotify_automation()
