"""
🎵 Spotify Automation Service
Control Spotify playback, search songs, manage playlists.
"""

import logging
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from typing import Optional, List, Dict
import os
from pathlib import Path

# Load .env file from project root
try:
    from dotenv import load_dotenv
    # Get project root (3 levels up from this file: music -> services -> jarvis)
    project_root = Path(__file__).parent.parent.parent
    env_path = project_root / '.env'
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
        print(f"✅ Loaded .env from: {env_path}")
    else:
        print(f"⚠️ .env file not found at: {env_path}")
except ImportError:
    print("⚠️ python-dotenv not installed, using system env vars")

logger = logging.getLogger(__name__)


class SpotifyAutomation:
    """Spotify automation with Spotipy."""
    
    def __init__(self):
        """Initialize Spotify automation."""
        logger.info("🎵 Initializing Spotify Automation...")
        
        # Spotify API credentials (get from https://developer.spotify.com)
        self.client_id = os.getenv('SPOTIFY_CLIENT_ID', '')
        self.client_secret = os.getenv('SPOTIFY_CLIENT_SECRET', '')
        # Use http://127.0.0.1:8888 instead of localhost (Spotify accepts this)
        self.redirect_uri = os.getenv('SPOTIFY_REDIRECT_URI', 'http://127.0.0.1:8888')
        
        self.sp = None
        
        # Initialize if credentials available
        if self.client_id and self.client_secret:
            try:
                self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
                    client_id=self.client_id,
                    client_secret=self.client_secret,
                    redirect_uri=self.redirect_uri,
                    scope="user-read-playback-state user-modify-playback-state user-read-currently-playing playlist-read-private playlist-modify-private playlist-modify-public user-library-read user-library-modify"
                ))
                logger.info("✅ Spotify API connected successfully!")
            except Exception as e:
                logger.warning(f"⚠️ Spotify API not configured: {e}")
        else:
            logger.warning("⚠️ Spotify credentials not found. Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET environment variables.")
        
        logger.info("✅ Spotify Automation initialized")
    
    def play(self, query: Optional[str] = None) -> Dict:
        """
        Play music on Spotify.
        
        Args:
            query: Song/artist/playlist to search and play. If None, resumes current.
            
        Returns:
            Result dictionary
        """
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured. Need API credentials.'}
            
            if query:
                # Search and play
                logger.info(f"🎵 Searching Spotify for: {query}")
                results = self.sp.search(q=query, limit=1, type='track')
                
                if results['tracks']['items']:
                    track = results['tracks']['items'][0]
                    track_uri = track['uri']
                    track_name = track['name']
                    artist_name = track['artists'][0]['name']
                    
                    logger.info(f"▶️ Playing: {track_name} by {artist_name}")
                    self.sp.start_playback(uris=[track_uri])
                    
                    return {
                        'success': True,
                        'message': f"Now playing: {track_name} by {artist_name}",
                        'track': track_name,
                        'artist': artist_name
                    }
                else:
                    return {'success': False, 'message': f'No results found for: {query}'}
            else:
                # Resume playback
                logger.info("▶️ Resuming playback")
                self.sp.start_playback()
                return {'success': True, 'message': 'Playback resumed'}
                
        except Exception as e:
            logger.error(f"Spotify play error: {e}")
            return {'success': False, 'message': str(e)}
    
    def pause(self) -> Dict:
        """Pause Spotify playback."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info("⏸️ Pausing playback")
            self.sp.pause_playback()
            return {'success': True, 'message': 'Playback paused'}
            
        except Exception as e:
            logger.error(f"Spotify pause error: {e}")
            return {'success': False, 'message': str(e)}
    
    def next_track(self) -> Dict:
        """Skip to next track."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info("⏭️ Next track")
            self.sp.next_track()
            return {'success': True, 'message': 'Skipped to next track'}
            
        except Exception as e:
            logger.error(f"Spotify next error: {e}")
            return {'success': False, 'message': str(e)}
    
    def previous_track(self) -> Dict:
        """Go to previous track."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info("⏮️ Previous track")
            self.sp.previous_track()
            return {'success': True, 'message': 'Went to previous track'}
            
        except Exception as e:
            logger.error(f"Spotify previous error: {e}")
            return {'success': False, 'message': str(e)}
    
    def volume(self, level: int) -> Dict:
        """
        Set volume level.
        
        Args:
            level: Volume level 0-100
            
        Returns:
            Result dictionary
        """
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            # Clamp volume to 0-100
            level = max(0, min(100, level))
            
            logger.info(f"🔊 Setting volume to {level}%")
            self.sp.volume(level)
            return {'success': True, 'message': f'Volume set to {level}%'}
            
        except Exception as e:
            logger.error(f"Spotify volume error: {e}")
            return {'success': False, 'message': str(e)}
    
    def get_current_track(self) -> Dict:
        """Get currently playing track info."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            current = self.sp.current_playback()
            
            if current and current['item']:
                track = current['item']
                return {
                    'success': True,
                    'track': track['name'],
                    'artist': track['artists'][0]['name'],
                    'album': track['album']['name'],
                    'is_playing': current['is_playing'],
                    'progress': current['progress_ms'],
                    'duration': track['duration_ms']
                }
            else:
                return {'success': False, 'message': 'Nothing currently playing'}
                
        except Exception as e:
            logger.error(f"Get current track error: {e}")
            return {'success': False, 'message': str(e)}
    
    def shuffle(self, state: bool = True) -> Dict:
        """Toggle shuffle mode."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info(f"🔀 Shuffle: {'ON' if state else 'OFF'}")
            self.sp.shuffle(state)
            return {'success': True, 'message': f"Shuffle {'enabled' if state else 'disabled'}"}
            
        except Exception as e:
            logger.error(f"Spotify shuffle error: {e}")
            return {'success': False, 'message': str(e)}
    
    def repeat(self, state: str = 'context') -> Dict:
        """
        Set repeat mode.
        
        Args:
            state: 'track', 'context', or 'off'
        """
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info(f"🔁 Repeat: {state}")
            self.sp.repeat(state)
            return {'success': True, 'message': f"Repeat set to {state}"}
            
        except Exception as e:
            logger.error(f"Spotify repeat error: {e}")
            return {'success': False, 'message': str(e)}
    
    def play_playlist(self, playlist_name: str) -> Dict:
        """Search and play a playlist."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info(f"🎵 Searching for playlist: {playlist_name}")
            results = self.sp.search(q=playlist_name, limit=1, type='playlist')
            
            if results['playlists']['items']:
                playlist = results['playlists']['items'][0]
                playlist_uri = playlist['uri']
                playlist_name = playlist['name']
                
                logger.info(f"▶️ Playing playlist: {playlist_name}")
                self.sp.start_playback(context_uri=playlist_uri)
                
                return {
                    'success': True,
                    'message': f"Now playing playlist: {playlist_name}"
                }
            else:
                return {'success': False, 'message': f'No playlist found: {playlist_name}'}
                
        except Exception as e:
            logger.error(f"Play playlist error: {e}")
            return {'success': False, 'message': str(e)}
    
    def get_playlists(self) -> Dict:
        """Get user's playlists."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            playlists = self.sp.current_user_playlists(limit=50)
            
            playlist_list = [
                {
                    'name': p['name'],
                    'tracks': p['tracks']['total'],
                    'id': p['id']
                }
                for p in playlists['items']
            ]
            
            return {
                'success': True,
                'playlists': playlist_list,
                'count': len(playlist_list)
            }
            
        except Exception as e:
            logger.error(f"Get playlists error: {e}")
            return {'success': False, 'message': str(e)}
    
    def add_to_queue(self, query: str) -> Dict:
        """Add track to queue."""
        try:
            if not self.sp:
                return {'success': False, 'message': 'Spotify not configured'}
            
            logger.info(f"🎵 Searching to add to queue: {query}")
            results = self.sp.search(q=query, limit=1, type='track')
            
            if results['tracks']['items']:
                track = results['tracks']['items'][0]
                track_uri = track['uri']
                track_name = track['name']
                artist_name = track['artists'][0]['name']
                
                self.sp.add_to_queue(track_uri)
                
                return {
                    'success': True,
                    'message': f"Added to queue: {track_name} by {artist_name}"
                }
            else:
                return {'success': False, 'message': f'No results found for: {query}'}
                
        except Exception as e:
            logger.error(f"Add to queue error: {e}")
            return {'success': False, 'message': str(e)}


# Singleton instance
_spotify_automation = None

def get_spotify_automation():
    """Get singleton instance of Spotify automation."""
    global _spotify_automation
    if _spotify_automation is None:
        _spotify_automation = SpotifyAutomation()
    return _spotify_automation
