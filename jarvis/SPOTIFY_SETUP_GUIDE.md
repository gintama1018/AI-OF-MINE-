# 🎵 SPOTIFY AUTOMATION SETUP GUIDE

## 🚀 Quick Start

JARVIS can now control your Spotify! Play songs, skip tracks, adjust volume, manage playlists - all with voice/text commands.

---

## 📋 PREREQUISITES

1. **Spotify Account** (Free or Premium - Premium recommended for full features)
2. **Spotify Desktop App** or **Web Player** running
3. **Spotify Developer Account** (Free - we'll set this up)

---

## 🔧 SETUP STEPS

### Step 1: Get Spotify API Credentials

1. **Go to Spotify Developer Dashboard**
   - Visit: https://developer.spotify.com/dashboard
   - Log in with your Spotify account

2. **Create a New App**
   - Click **"Create App"**
   - App Name: `JARVIS Spotify Controller` (or any name)
   - App Description: `Voice-controlled Spotify automation`
   - Redirect URI: `http://localhost:8888/callback`
   - Which API/SDKs are you planning to use? Check **Web API**
   - Agree to Terms of Service
   - Click **"Create"**

3. **Get Your Credentials**
   - You'll see your new app dashboard
   - Click **"Settings"**
   - You'll find:
     - **Client ID** (looks like: `a1b2c3d4e5f6g7h8i9j0`)
     - **Client Secret** (click "View client secret" - looks like: `z9y8x7w6v5u4t3s2r1q0`)
   - ⚠️ **KEEP THESE SECRET!** Don't share them!

4. **Verify Redirect URI**
   - In Settings, under "Redirect URIs"
   - Make sure `http://localhost:8888/callback` is listed
   - If not, click "Edit Settings" → Add it → Save

---

### Step 2: Configure JARVIS

**Option A: Environment Variables (Recommended)**

1. **Windows PowerShell:**
   ```powershell
   # Set for current session
   $env:SPOTIFY_CLIENT_ID = "your_client_id_here"
   $env:SPOTIFY_CLIENT_SECRET = "your_client_secret_here"
   
   # Set permanently (system-wide)
   [System.Environment]::SetEnvironmentVariable('SPOTIFY_CLIENT_ID', 'your_client_id_here', 'User')
   [System.Environment]::SetEnvironmentVariable('SPOTIFY_CLIENT_SECRET', 'your_client_secret_here', 'User')
   ```

2. **Or use Windows System Settings:**
   - Search for "Environment Variables" in Windows
   - Click "Edit the system environment variables"
   - Click "Environment Variables" button
   - Under "User variables", click "New"
   - Add:
     - Variable: `SPOTIFY_CLIENT_ID`
     - Value: `your_client_id_here`
   - Repeat for `SPOTIFY_CLIENT_SECRET`
   - Click OK, restart terminal

**Option B: Create a `.env` file (Alternative)**

1. Create a file named `.env` in the `jarvis` folder:
   ```
   SPOTIFY_CLIENT_ID=your_client_id_here
   SPOTIFY_CLIENT_SECRET=your_client_secret_here
   ```

2. Install python-dotenv (if not already installed):
   ```bash
   pip install python-dotenv
   ```

3. Load it in your code (already handled in `spotify_automation.py`)

---

### Step 3: First-Time Authentication

1. **Start JARVIS server**
   ```bash
   python ui/ui_server.py
   ```

2. **Send a Spotify command** (any command)
   ```
   "spotify play imagine dragons"
   ```

3. **Authorize in Browser**
   - A browser window will automatically open
   - URL: `https://accounts.spotify.com/authorize?...`
   - You'll see "JARVIS Spotify Controller wants to access your Spotify account"
   - Click **"Agree"**
   - You'll be redirected to `http://localhost:8888/callback?code=...`
   - The page will say "Connection refused" - **THIS IS NORMAL!**
   - Copy the **ENTIRE URL** from the browser address bar

4. **Paste URL in Terminal**
   - Go back to your terminal
   - You'll see: `Enter the URL you were redirected to:`
   - Paste the full URL and press Enter

5. **Authentication Complete!**
   - spotipy will save a `.cache` file with your auth token
   - Next time, it will use this automatically (no browser needed)
   - Token expires after 1 hour, but auto-refreshes

---

## 🎮 COMMANDS

### ▶️ Playback Control
```
spotify play                      # Resume playback
spotify play imagine dragons      # Search and play song
spotify play workout              # Search and play playlist
spotify pause                     # Pause
spotify next                      # Next track
spotify previous                  # Previous track
spotify volume 50                 # Set volume to 50%
```

### 🎵 Playlists & Queue
```
spotify playlist coding           # Play a playlist
spotify playlists                 # List your playlists
spotify queue believer            # Add song to queue
spotify current                   # What's playing now?
```

### 🔀 Settings
```
spotify shuffle on                # Enable shuffle
spotify shuffle off               # Disable shuffle
```

---

## 🐛 TROUBLESHOOTING

### ❌ "Spotify not configured. Need API credentials."
- **Problem:** Environment variables not set
- **Solution:** Double-check Step 2, restart terminal/server after setting env vars

### ❌ "No active device found"
- **Problem:** Spotify app not running
- **Solution:** 
  - Open Spotify Desktop App or Web Player (spotify.com/player)
  - Start playing something manually first
  - Then try JARVIS commands

### ❌ "Token expired"
- **Problem:** Auth token expired (happens after 1 hour)
- **Solution:** Delete `.cache` file, re-authenticate (Step 3)

### ❌ Browser doesn't open for authentication
- **Problem:** Auto-open failed
- **Solution:** 
  - Manually open the URL shown in terminal
  - Complete authorization
  - Copy redirect URL back to terminal

### ❌ "Premium required for this operation"
- **Problem:** Some features need Spotify Premium
- **Solution:** 
  - Play/pause/next/previous work on Free
  - Volume control, device selection require Premium
  - Upgrade to Premium or use basic commands

---

## 🔐 SECURITY NOTES

1. **Never commit credentials to Git:**
   - Add `.env` and `.cache` to `.gitignore`
   - Client secret should stay secret!

2. **Rotate credentials if exposed:**
   - Go to Spotify Dashboard → Settings → "Reset client secret"

3. **Token storage:**
   - `.cache` file contains your access token
   - Keep it private (already in `.gitignore`)

---

## 📚 API SCOPES (What JARVIS Can Do)

Current scopes (configured in `spotify_automation.py`):
- `user-read-playback-state` - See what's playing
- `user-modify-playback-state` - Control playback (play/pause/next)
- `user-read-currently-playing` - Current track info
- `playlist-read-private` - Access your playlists
- `playlist-modify-private` - Edit private playlists
- `playlist-modify-public` - Edit public playlists
- `user-library-read` - Read saved songs
- `user-library-modify` - Like/unlike songs

Need more? Edit `scope` parameter in `SpotifyAutomation.__init__()`.

---

## 🚀 ADVANCED USAGE

### Custom redirect URI
If `localhost:8888` is busy, change it:

1. In Spotify Dashboard → Settings → Redirect URIs
2. Add new URI (e.g., `http://localhost:9999/callback`)
3. Set environment variable:
   ```powershell
   $env:SPOTIFY_REDIRECT_URI = "http://localhost:9999/callback"
   ```

### Use with multiple devices
```python
# In spotify_automation.py, add device selection:
def play(self, query=None, device_id=None):
    self.sp.start_playback(device_id=device_id, ...)
```

---

## 📞 SUPPORT

- **Spotify API Docs:** https://developer.spotify.com/documentation/web-api
- **Spotipy Docs:** https://spotipy.readthedocs.io
- **JARVIS Issues:** Check `AUTOMATION_TESTING_GUIDE.md`

---

## ✅ QUICK TEST CHECKLIST

After setup, test these commands:
- [ ] `spotify play` - Resumes playback
- [ ] `spotify pause` - Pauses
- [ ] `spotify next` - Skips track
- [ ] `spotify volume 75` - Changes volume
- [ ] `spotify play lofi hip hop` - Searches and plays
- [ ] `spotify current` - Shows now playing
- [ ] `spotify playlists` - Lists your playlists

If all work → **SETUP COMPLETE!** 🎉

---

**Enjoy your AI-powered Spotify control! 🎵✨**
