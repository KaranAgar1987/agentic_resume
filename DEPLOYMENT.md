# Deployment Guide

## Prerequisites

- Ollama installed and running (or cloud service)
- Backend deployed (Railway/Render)
- Frontend deployed (Vercel)

## Step-by-Step Deployment

### 1. Backend Setup

#### Option A: Railway

1. Sign up at [railway.app](https://railway.app)
2. Create new project from GitHub repo
3. Add service → Select `backend/` directory
4. Add environment variables:
   ```
   OLLAMA_BASE_URL=http://your-ollama-server:11434
   OLLAMA_MODEL=llama3.1:8b
   CHROMA_DB_PATH=./data/chroma_db
   DATABASE_URL=sqlite:///./data/app.db
   ADMIN_API_KEY=your-secret-key
   CORS_ORIGINS=https://your-frontend.vercel.app
   ```
5. Deploy

#### Option B: Render

1. Sign up at [render.com](https://render.com)
2. Create new Web Service
3. Connect GitHub repo
4. Settings:
   - **Build Command:** `cd backend && pip install -r requirements.txt`
   - **Start Command:** `cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Root Directory:** `backend/`
5. Add environment variables (same as Railway)
6. Deploy

### 2. Ollama Setup

**Option 1: Local Server (VPS)**
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull model
ollama pull llama3.1:8b

# Run server
ollama serve
```

**Option 2: Cloud Service**
- Use Ollama cloud service if available
- Update `OLLAMA_BASE_URL` in backend env

**Option 3: OpenAI Fallback**
- Set `OPENAI_API_KEY` in backend
- Modify LLM service to use OpenAI instead

### 3. Frontend Setup (Vercel)

1. Sign up at [vercel.com](https://vercel.com)
2. Import GitHub repository
3. Settings:
   - **Root Directory:** `frontend/`
   - **Framework Preset:** Next.js
   - **Build Command:** `npm run build`
4. Add environment variable:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.railway.app
   ```
5. Deploy

### 4. Initial Resume Ingestion

After deployment, ingest the resume:

```bash
# SSH into backend server or run locally
cd backend
python scripts/ingest.py --resume ../data/resume/Karan_Agarwal_Test_Architect_SVP.docx
```

Or use admin API:
```bash
curl -X POST https://your-backend.railway.app/api/admin/reindex \
  -H "X-API-Key: your-admin-key"
```

### 5. Verify Deployment

1. Check backend health: `https://your-backend.railway.app/health`
2. Check frontend: `https://your-frontend.vercel.app`
3. Test chat functionality
4. Test voice input/output

## Troubleshooting

### Backend Issues

- **Ollama connection failed:** Check `OLLAMA_BASE_URL` and ensure Ollama is running
- **ChromaDB errors:** Ensure `CHROMA_DB_PATH` is writable
- **Import errors:** Check all dependencies in `requirements.txt`

### Frontend Issues

- **API connection failed:** Verify `NEXT_PUBLIC_API_URL` is correct
- **CORS errors:** Add frontend URL to `CORS_ORIGINS` in backend
- **Build errors:** Check Node.js version (should be 18+)

### Voice Issues

- **STT not working:** Install Whisper or set `OPENAI_API_KEY`
- **TTS not working:** Install Coqui TTS: `pip install TTS`

## Monitoring

- Backend logs: Check Railway/Render logs
- Frontend logs: Check Vercel logs
- Health endpoint: `/health` shows system status
- Admin stats: `/api/admin/stats` (requires API key)

