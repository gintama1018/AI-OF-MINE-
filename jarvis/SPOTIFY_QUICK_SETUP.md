# 🎵 SPOTIFY QUICK SETUP - UPDATED FOR SECURE REDIRECT

## ✅ **WORKING SOLUTION (No HTTPS Required)**

Spotify accepts `http://127.0.0.1` as a secure localhost alternative!

---

## 🚀 **5-MINUTE SETUP:**

### **Step 1: Create Spotify App**

1. Go to: **https://developer.spotify.com/dashboard**
2. Log in with your Spotify account
3. Click **"Create App"**

### **Step 2: Fill App Details**

```
App Name: JARVIS Spotify Controller
App Description: AI voice control for Spotify
Redirect URI: http://127.0.0.1:8888
```

⚠️ **IMPORTANT:** Use `http://127.0.0.1:8888` (NOT localhost!)

4. Check **"Web API"** checkbox
5. Agree to Terms → Click **"Save"**

### **Step 3: Get Your Credentials**

1. Click **"Settings"** button
2. You'll see:
   - **Client ID** - Copy this!
   - **Client Secret** - Click "View client secret" → Copy this!

### **Step 4: Set Environment Variables**

**Open PowerShell and run:**

```powershell
# Set for current session
$env:SPOTIFY_CLIENT_ID = "paste_your_client_id_here"
$env:SPOTIFY_CLIENT_SECRET = "paste_your_client_secret_here"
```

**OR set permanently:**

```powershell
# Permanent (survives restarts)
[System.Environment]::SetEnvironmentVariable('SPOTIFY_CLIENT_ID', 'your_client_id', 'User')
[System.Environment]::SetEnvironmentVariable('SPOTIFY_CLIENT_SECRET', 'your_client_secret', 'User')
```

### **Step 5: Restart JARVIS**

1. **Stop current server** (Ctrl+C in terminal)
2. **Close and reopen PowerShell** (to load new env variables)
3. **Start JARVIS again:**
   ```powershell
   cd "c:\Users\hp\ONE LAST TIME\jarvis"
   python ui/ui_server.py
   ```

### **Step 6: Test Spotify Commands**

1. Open browser: `http://localhost:5000`
2. Type command: `spotify play imagine dragons`
3. **First time:** Browser opens for authorization
   - Click **"Agree"**
   - You'll be redirected to `http://127.0.0.1:8888?code=...`
   - Page shows error - **THIS IS NORMAL!**
   - Copy the FULL URL from address bar
   - Paste in JARVIS terminal when prompted
4. **Done!** Token saved, next commands work automatically

---

## 🎯 **ALTERNATIVE: Use Spotify's New Redirect**

If `127.0.0.1` still doesn't work, use this workaround:

### **Option A: Use Spotify's OAuth Playground**

1. In Spotify Dashboard → **Settings**
2. Redirect URI: `https://open.spotify.com/`
3. Update environment variable:
   ```powershell
   $env:SPOTIFY_REDIRECT_URI = "https://open.spotify.com/"
   ```

### **Option B: No Redirect URI (Manual Token)**

1. Use Spotify's Web Console to get a token manually
2. Go to: https://developer.spotify.com/console/
3. Click any endpoint → "Get Token"
4. Copy access token (valid for 1 hour)
5. Modify code to use manual token

---

## ✅ **VERIFICATION CHECKLIST**

After setup, check:

- [ ] App created in Spotify Dashboard
- [ ] Redirect URI is `http://127.0.0.1:8888`
- [ ] Client ID copied correctly
- [ ] Client Secret copied correctly
- [ ] Environment variables set
- [ ] PowerShell restarted (for env vars to load)
- [ ] JARVIS server restarted
- [ ] No warnings about "Spotify credentials not found"

---

## 🐛 **TROUBLESHOOTING**

### **"Redirect URI not secure"**
✅ Use `http://127.0.0.1:8888` instead of `localhost`

### **"Spotify credentials not found"**
Check environment variables:
```powershell
echo $env:SPOTIFY_CLIENT_ID
echo $env:SPOTIFY_CLIENT_SECRET
```
If empty → Set them again and restart terminal

### **"Invalid redirect URI"**
Make sure Spotify Dashboard has EXACT match:
- Dashboard: `http://127.0.0.1:8888`
- Code: Uses same URI (already updated)

### **"Token expired"**
Delete `.cache` file in jarvis folder and re-authenticate

---

## 📖 **FULL DOCUMENTATION**

For detailed guide with screenshots:
- See: `SPOTIFY_SETUP_GUIDE.md`

---

## 🎵 **COMMANDS TO TRY:**

```
spotify play lofi hip hop
spotify pause
spotify next
spotify volume 75
spotify current
spotify playlists
spotify queue imagine dragons
spotify shuffle on
```

---

**Setup working? Start controlling Spotify with your voice!** 🎵✨
