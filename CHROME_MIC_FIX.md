# Chrome Microphone Fix - Step by Step

## You're using Chrome - Follow these exact steps:

### Step 1: macOS System Preferences
1. System Preferences should be open now
2. Click **"Microphone"** in the left sidebar
3. **Find "Google Chrome"** in the list
4. **Check the box** ✅ next to it
5. Close System Preferences

### Step 2: Chrome Site Settings
1. In Chrome, go to: `chrome://settings/content/microphone`
2. Make sure **"Ask before accessing"** is ON
3. Under **"Allowed"**, you should see `http://localhost:3000`
   - If not, click **"Add"** and enter: `http://localhost:3000`
4. Make sure it's set to **"Allow"**

### Step 3: Reset Chrome Permissions (if needed)
1. Go to: `chrome://settings/content/microphone`
2. Find `localhost:3000` in the list
3. Click the **trash icon** to remove it
4. Refresh your app page
5. Click microphone button
6. Click **"Allow"** when Chrome asks

### Step 4: Test with Simple HTML Page
I created a simple test page. Open this in Chrome:

```
http://localhost:3000/test-mic-simple.html
```

This will test microphone access without React/Next.js complexity.

### Step 5: Check Chrome Flags (if still not working)
1. Go to: `chrome://flags`
2. Search for: `unsafely-treat-insecure-origin-as-secure`
3. Add: `http://localhost:3000`
4. Relaunch Chrome

### Step 6: Nuclear Option - Reset Chrome
If nothing works:
1. Close Chrome completely
2. Go to: `chrome://settings/content/microphone`
3. Click **"Clear all"** under Allowed/Blocked
4. Restart Chrome
5. Go to your app
6. Click microphone - should prompt for permission

## Quick Test Commands

Open Chrome DevTools Console (F12) and run:

```javascript
// Test 1: Check if API exists
console.log('MediaDevices:', navigator.mediaDevices);
console.log('getUserMedia:', navigator.mediaDevices?.getUserMedia);

// Test 2: Try to get microphone
navigator.mediaDevices.getUserMedia({ audio: true })
  .then(stream => {
    console.log('✅ SUCCESS!', stream);
    stream.getTracks().forEach(t => t.stop());
  })
  .catch(err => {
    console.error('❌ ERROR:', err.name, err.message);
  });
```

This will show you the exact error.

## Common Issues

1. **Chrome not in System Preferences list?**
   - Use Chrome once (try to access mic)
   - Then check System Preferences again
   - It should appear

2. **Permission prompt not showing?**
   - Check Chrome address bar for microphone icon
   - Click it and set to "Allow"
   - Or go to `chrome://settings/content/microphone`

3. **Using 127.0.0.1 instead of localhost?**
   - Use `http://localhost:3000` (not `127.0.0.1`)
   - Permissions are domain-specific

