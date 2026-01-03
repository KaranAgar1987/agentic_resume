# Agentic Resume - AI-Powered Interactive Resume

An intelligent, interactive resume system where an AI agent ("Agentic Karan") answers questions about Karan Agarwal's profile, experience, and achievements through text and voice interactions.

## 🚀 Features

- **AI-Powered Chat**: Ask questions and get intelligent responses based on resume data
- **Voice Interaction**: Speak questions and hear responses (STT + TTS)
- **RAG Architecture**: Retrieval-Augmented Generation for accurate, grounded answers
- **Professional UI**: Modern, responsive design with profile showcase
- **Learning System**: Tracks Q&A patterns to improve over time

## 🏗️ Architecture

- **Backend**: FastAPI (Python) with Ollama/OpenAI LLM
- **Frontend**: Next.js 14 (React) with TypeScript
- **Vector DB**: ChromaDB for semantic search
- **STT**: OpenAI Whisper (local or API)
- **TTS**: Browser Web Speech API

## 📁 Project Structure

```
agentic-resume/
├── backend/          # FastAPI backend
│   ├── app/         # Application code
│   ├── scripts/     # Utility scripts
│   └── requirements.txt
├── frontend/        # Next.js frontend
│   ├── app/         # Next.js app directory
│   └── package.json
└── data/            # Resume data and vector DB
```

## 🛠️ Setup

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Ingest resume
python scripts/ingest.py --resume ../data/resume/your-resume.docx --clear

# Run server
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## 🔧 Configuration

- **Ollama**: Set `OLLAMA_BASE_URL` and `OLLAMA_MODEL` in `.env`
- **OpenAI**: Set `OPENAI_API_KEY` for LLM/TTS fallback
- **ChromaDB**: Configure `CHROMA_DB_PATH` in `.env`

## 📝 API Endpoints

- `POST /api/chat` - Chat with the AI agent
- `POST /api/voice/transcribe` - Speech-to-text
- `POST /api/voice/synthesize` - Text-to-speech
- `GET /api/profile` - Get profile information
- `GET /api/profile/skills` - Get skills
- `GET /api/profile/background` - Get background

## 📚 Documentation

See individual markdown files for detailed documentation:
- `PAGE_DESIGN.md` - UI/UX design documentation
- `DEPLOYMENT.md` - Deployment guide
- `VOICE_SETUP.md` - Voice features setup

## 🎯 Usage

1. Start backend server (port 8000)
2. Start frontend dev server (port 3000)
3. Open http://localhost:3000
4. Ask questions via text or voice
5. Get intelligent responses based on resume data

## 📄 License

Private project - All rights reserved

## 👤 Author

Karan Agarwal - Senior Test Architect & QE Leader
