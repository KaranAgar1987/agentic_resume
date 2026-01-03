# Ollama Metal/GPU Error Fix

## Problem
Ollama is failing with Metal (GPU) compatibility errors on your Mac. This is a known issue with certain Mac configurations.

## Solutions (Choose One)

### Option 1: Use OpenAI API (Recommended - Easiest)

1. Get an OpenAI API key:
   - Go to https://platform.openai.com/api-keys
   - Create a new API key
   - Copy it

2. Add to backend `.env` file:
   ```bash
   cd agentic-resume/backend
   # Edit .env file (create if doesn't exist)
   OPENAI_API_KEY=sk-your-key-here
   ```

3. Restart backend server
   - The system will automatically use OpenAI instead of Ollama

**Cost**: ~$0.002 per request (very cheap for testing)

---

### Option 2: Fix Ollama (Try CPU Mode)

1. Stop Ollama:
   ```bash
   brew services stop ollama
   ```

2. Set environment variable and restart:
   ```bash
   export OLLAMA_NUM_GPU=0
   ollama serve
   ```

3. In a new terminal, test:
   ```bash
   ollama run llama3.1:8b "Hello"
   ```

4. If it works, update your backend to use CPU mode (already done in code)

---

### Option 3: Update Ollama

```bash
brew upgrade ollama
ollama pull llama3.1:8b
```

Then restart:
```bash
brew services restart ollama
```

---

### Option 4: Use Different Model

Try a smaller model that might work better:
```bash
ollama pull llama3.2:3b
```

Then update `.env`:
```
OLLAMA_MODEL=llama3.2:3b
```

---

## Quick Test

After fixing, test the API:
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'
```

## Recommended: Use OpenAI

For production use, OpenAI API is more reliable. The code now automatically falls back to OpenAI if Ollama fails, but you need to set `OPENAI_API_KEY` in your `.env` file.

