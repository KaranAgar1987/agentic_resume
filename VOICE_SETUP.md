# Voice Setup Guide

## Current Status

### Speech-to-Text (STT) - ✅ Working
- **Service**: OpenAI Whisper (local)
- **Status**: Model downloaded and ready
- **First use**: May take 10-30 seconds to load model
- **Format**: Supports WebM, WAV, MP3

### Text-to-Speech (TTS) - ⚠️ Limited
- **Issue**: TTS package requires Python 3.10+, but you're using Python 3.9
- **Current**: TTS is disabled
- **Options**: See solutions below

## Solutions for TTS

### Option 1: Use Browser's Built-in TTS (Recommended)
The frontend can use the browser's Web Speech API instead:

```typescript
// In VoiceOutput.tsx, use browser TTS
const synth = window.speechSynthesis;
const utterance = new SpeechSynthesisUtterance(text);
synth.speak(utterance);
```

### Option 2: Upgrade Python to 3.10+
```bash
# Install Python 3.10+ via Homebrew
brew install python@3.11

# Recreate venv with new Python
cd backend
rm -rf venv
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Option 3: Use OpenAI TTS API
Add OpenAI TTS API support (requires API key):
- Set `OPENAI_API_KEY` in `.env`
- Modify TTS service to use OpenAI API

## Testing Voice Features

### Test STT (Speech-to-Text):
1. Open frontend: `http://localhost:3000`
2. Click microphone button
3. Speak clearly
4. Click again to stop
5. Text should appear in input field

### Test TTS (Text-to-Speech):
- Currently disabled due to Python version
- Use browser TTS option (see Option 1 above)

## Troubleshooting

### STT Not Working:
- Check microphone permissions in System Preferences
- Check browser console for errors
- Verify Whisper model is loaded (check server logs)
- Try speaking more clearly/loudly

### TTS Not Working:
- Expected: TTS requires Python 3.10+
- Use browser TTS as workaround (Option 1)

## Quick Fix: Enable Browser TTS

I can update the frontend to use browser's built-in TTS instead of the backend. This will work immediately without any Python version changes. Would you like me to implement this?

