# 🔧 FIX: Invalid Redirect URI Error

## ❌ PROBLEM:
You're seeing **"Invalid Redirect URI"** when trying to use Spotify commands.

This happens when the redirect URI in your **Spotify Dashboard** doesn't match what's in the code.

---

## ✅ SOLUTION (2 STEPS):

### **Step 1: Update Spotify Dashboard**

1. **Go to Spotify Developer Dashboard:**
   ```
   https://developer.spotify.com/dashboard
   ```

2. **Click on your app** (JARVIS Spotify Controller)

3. **Click "Settings" button** (top right)

4. **Find "Redirect URIs" section**

5. **Click "Edit Settings"**

6. **DELETE the current redirect URI** (if any)

7. **Add this EXACT redirect URI:**
   ```
   http://localhost:8888/callback
   ```
   ⚠️ **IMPORTANT:** Type it EXACTLY - copy/paste to avoid typos!

8. **Click "Add"**

9. **Click "Save"** at the bottom

---

### **Step 2: Already Done!**

I've already updated your `.env` file to match:
```
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
```

Server has reloaded with the correct URI!

---

## 🎯 VERIFY IT'S WORKING:

1. **Open browser:** http://localhost:5000

2. **Type command:** `spotify play imagine dragons`

3. **First time only:**
   - Browser opens for Spotify authorization
   - Click **"Agree"**
   - You'll be redirected to `http://localhost:8888/callback?code=...`
   - Page shows error - **THIS IS NORMAL!**
   - Copy the **FULL URL** from browser address bar
   - Paste in terminal where JARVIS is running
   - Press Enter

4. **Done!** Next commands work automatically

---

## 🐛 STILL NOT WORKING?

### **Check Redirect URI Matches Exactly:**

**Spotify Dashboard:** `http://localhost:8888/callback`  
**Your .env file:** `http://localhost:8888/callback`

They MUST be **identical** including:
- `http://` (not https)
- `localhost` (not 127.0.0.1)
- `:8888` (port number)
- `/callback` (path)

---

## 🔄 ALTERNATIVE: Use 127.0.0.1

If `localhost` still doesn't work in Spotify Dashboard:

**Option 1: Try without /callback**
```
Spotify Dashboard: http://localhost:8888
.env file: http://localhost:8888
```

**Option 2: Use 127.0.0.1**
```
Spotify Dashboard: http://127.0.0.1:8888
.env file: http://127.0.0.1:8888
```

After changing, **restart the server**:
```powershell
# Stop current server (Ctrl+C)
# Start again
cd "c:\Users\hp\ONE LAST TIME\jarvis"
python ui/ui_server.py
```

---

## 📋 QUICK CHECKLIST:

- [ ] Spotify Dashboard has redirect URI
- [ ] Redirect URI is exactly `http://localhost:8888/callback`
- [ ] Clicked "Save" in Spotify Dashboard
- [ ] `.env` file has matching URI
- [ ] Server restarted
- [ ] Try `spotify play imagine dragons` command

---

## ✅ CURRENT STATUS:

```
✅ .env file updated to: http://localhost:8888/callback
✅ Server restarted and running
✅ Spotify API connected
⏳ Waiting for you to update Spotify Dashboard
```

---

## 🎵 AFTER FIX:

Once you update the Spotify Dashboard redirect URI, you can use these commands:

```
spotify play imagine dragons
spotify pause
spotify next
spotify volume 75
spotify playlists
spotify current
```

**The redirect URI must match EXACTLY - that's the key!** 🔑
