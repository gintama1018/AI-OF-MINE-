# 🎵 SPOTIFY AUTOMATION - QUICK REFERENCE

## ⚡ SETUP STATUS
Check if Spotify is configured:
```python
python -c "import os; print('✅ Configured' if os.getenv('SPOTIFY_CLIENT_ID') and os.getenv('SPOTIFY_CLIENT_SECRET') else '❌ Not configured - See SPOTIFY_SETUP_GUIDE.md')"
```

## 🎮 ESSENTIAL COMMANDS

### Play & Pause
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify play` | Resume playback | `spotify play` |
| `spotify play [query]` | Search & play song/artist/playlist | `spotify play imagine dragons` |
| `spotify pause` | Pause playback | `spotify pause` |

### Navigation
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify next` | Skip to next track | `spotify next` |
| `spotify previous` | Go to previous track | `spotify previous` |

### Volume
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify volume [0-100]` | Set volume level | `spotify volume 75` |

### Playlists
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify playlist [name]` | Play a playlist | `spotify playlist workout` |
| `spotify playlists` | List your playlists | `spotify playlists` |

### Queue
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify queue [song]` | Add to queue | `spotify queue believer` |

### Info
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify current` | Show now playing | `spotify current` |

### Settings
| Command | What It Does | Example |
|---------|-------------|---------|
| `spotify shuffle on` | Enable shuffle | `spotify shuffle on` |
| `spotify shuffle off` | Disable shuffle | `spotify shuffle off` |

## 🎯 USE CASES

### Morning Routine
```
spotify play morning vibes
spotify volume 40
```

### Work Focus
```
spotify playlist lofi hip hop
spotify shuffle on
```

### Party Mode
```
spotify playlist party hits
spotify volume 100
```

### Quick Control
```
spotify pause          # Take a call
spotify next          # Skip song
spotify volume 30      # Lower volume
spotify play          # Resume
```

## ⚡ TIPS & TRICKS

1. **Natural Search:**
   - Works with partial names: `spotify play imagine` finds Imagine Dragons
   - Try artist names, song titles, album names, playlist names

2. **Quick Resume:**
   - Just say `spotify play` with no query to resume where you left off

3. **Volume Control:**
   - Premium users: Volume control works instantly
   - Free users: May have limited volume API access

4. **Multiple Devices:**
   - Make sure Spotify is playing on the device you want to control
   - Open Spotify app first, start playing manually, then use JARVIS

5. **Queue Management:**
   - Add multiple songs: `spotify queue song1`, `spotify queue song2`
   - They play in order after current track

## 🐛 COMMON ISSUES

### "Spotify not configured"
👉 Run setup: See `SPOTIFY_SETUP_GUIDE.md`

### "No active device"
👉 Open Spotify app and start playing something first

### "Premium required"
👉 Some features (volume, device select) need Premium

### "Token expired"
👉 Delete `.cache` file and re-authenticate

## 🚀 ADVANCED COMBINATIONS

### With Gemini AI
```
open notepad and write a python script to control spotify
```

### With Voice Commands
```
[Say] "Hey JARVIS, spotify play my workout playlist"
```

### With Workflows (Future)
```
Create workflow: "Morning routine"
1. spotify play morning music
2. spotify volume 50
3. notify Good morning!
```

## 📊 FEATURE COMPARISON

| Feature | Free Spotify | Premium Spotify |
|---------|-------------|-----------------|
| Play/Pause | ✅ | ✅ |
| Next/Previous | ✅ | ✅ |
| Search Songs | ✅ | ✅ |
| Queue | ✅ | ✅ |
| Playlists | ✅ | ✅ |
| Volume Control | ⚠️ Limited | ✅ Full |
| Device Selection | ⚠️ Limited | ✅ Full |
| No Ads | ❌ | ✅ |

## 🎓 LEARNING PATH

1. **Beginner:** Start with `spotify play`, `spotify pause`, `spotify next`
2. **Intermediate:** Use playlists, queue, volume control
3. **Advanced:** Combine with Gemini AI for smart music selection
4. **Expert:** Create workflows with Spotify + other JARVIS features

---

**Ready to rock? Try: `spotify play your favorite artist`** 🎵🚀
