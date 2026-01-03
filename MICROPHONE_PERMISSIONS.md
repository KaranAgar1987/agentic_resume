# Microphone Permissions Setup

## Quick Fix Steps

### 1. macOS System Preferences
1. Open **System Preferences** (or **System Settings** on newer macOS)
2. Go to **Security & Privacy** → **Privacy** tab
3. Click **Microphone** in the left sidebar
4. **Check the box** next to your browser:
   - ✅ **Chrome** (if using Chrome)
   - ✅ **Safari** (if using Safari)
   - ✅ **Firefox** (if using Firefox)
   - ✅ **Edge** (if using Edge)

### 2. Browser Permissions
When you click the microphone button, the browser will ask for permission:

**Chrome/Edge:**
- Click **"Allow"** when prompted
- If you previously denied, go to:
  - Settings → Privacy and Security → Site Settings → Microphone
  - Find `localhost:3000` and set to "Allow"

**Safari:**
- Click **"Allow"** when prompted
- If denied, go to:
  - Safari → Settings → Websites → Microphone
  - Set `localhost` to "Allow"

**Firefox:**
- Click **"Allow"** when prompted
- If denied, go to:
  - Settings → Privacy & Security → Permissions → Microphone
  - Click "Settings" and allow for localhost

### 3. Test Microphone Access

After enabling permissions:

1. **Refresh the page** (important!)
2. Click the microphone button again
3. You should see "Recording..." appear
4. Speak clearly
5. Click again to stop

## Troubleshooting

### Still Not Working?

1. **Check if microphone works elsewhere:**
   - Try recording in another app (Notes, Voice Memos)
   - If it doesn't work there, it's a system issue

2. **Restart browser:**
   - Close all browser windows
   - Reopen and try again

3. **Check browser console:**
   - Press F12 (or Cmd+Option+I on Mac)
   - Look for errors in Console tab
   - Share any error messages

4. **Try different browser:**
   - Chrome usually has best support
   - Safari on Mac also works well

5. **Check URL:**
   - Must be `http://localhost:3000` (not `127.0.0.1`)
   - HTTPS sites need different permissions

## Common Error Messages

- **"NotAllowedError"**: Microphone permission denied → Enable in browser/system
- **"NotFoundError"**: No microphone detected → Check hardware
- **"NotReadableError"**: Mic in use by another app → Close other apps

## Quick Test Command

Open browser console (F12) and run:
```javascript
navigator.mediaDevices.getUserMedia({ audio: true })
  .then(stream => {
    console.log('✅ Microphone access granted!');
    stream.getTracks().forEach(track => track.stop());
  })
  .catch(err => {
    console.error('❌ Error:', err.name, err.message);
  });
```

This will tell you exactly what the permission issue is.

