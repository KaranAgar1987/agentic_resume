# Quick Fix for Ollama Error

## The Problem
Ollama is failing with Metal/GPU errors. The app now has OpenAI fallback built-in.

## Fastest Solution (2 minutes)

### Step 1: Get OpenAI API Key
1. Go to: https://platform.openai.com/api-keys
2. Sign up/login
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)

### Step 2: Create .env File
```bash
cd agentic-resume/backend
cp .env.example .env
```

### Step 3: Add Your OpenAI Key
Edit `.env` file and add:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

### Step 4: Restart Backend
```bash
# Stop current server (Ctrl+C)
# Then restart:
cd agentic-resume/backend
source venv/bin/activate
uvicorn app.main:app --reload
```

### Step 5: Test
Go to your app and ask: "Tell me more about yourself"

It should work now! ✅

---

## Alternative: Try to Fix Ollama

If you prefer to use Ollama (free but slower):

1. **Try CPU mode:**
   ```bash
   brew services stop ollama
   OLLAMA_NUM_GPU=0 ollama serve
   ```

2. **Or update Ollama:**
   ```bash
   brew upgrade ollama
   brew services restart ollama
   ```

3. **Or try smaller model:**
   ```bash
   ollama pull llama3.2:3b
   ```
   Then update `.env`:
   ```
   OLLAMA_MODEL=llama3.2:3b
   ```

---

## Cost Comparison

- **OpenAI GPT-3.5-turbo**: ~$0.002 per request (very cheap)
- **Ollama**: Free but requires working GPU/CPU setup

For testing, OpenAI is recommended as it's more reliable.

