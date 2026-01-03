# Project Structure

```
brainstorm_ideas/
├── agentic-resume/              # Main project
│   ├── backend/
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py          # FastAPI app
│   │   │   ├── config.py        # Config & env vars
│   │   │   ├── routes/
│   │   │   │   ├── chat.py      # Chat endpoints
│   │   │   │   ├── voice.py     # Voice endpoints
│   │   │   │   └── admin.py     # Profile update
│   │   │   ├── services/
│   │   │   │   ├── rag.py       # RAG retrieval
│   │   │   │   ├── llm.py       # LLM orchestration
│   │   │   │   ├── stt.py        # Speech-to-text
│   │   │   │   ├── tts.py        # Text-to-speech
│   │   │   │   └── learning.py   # Q&A pattern learning
│   │   │   ├── models/
│   │   │   │   ├── database.py   # SQLAlchemy models
│   │   │   │   └── schemas.py    # Pydantic schemas
│   │   │   └── utils/
│   │   │       ├── embeddings.py # Embedding generation
│   │   │       └── chunking.py   # Text chunking
│   │   ├── ingestion/
│   │   │   ├── resume_parser.py  # Extract from DOCX/PDF
│   │   │   └── indexer.py        # Build vector index
│   │   ├── requirements.txt
│   │   └── .env.example
│   │
│   ├── frontend/
│   │   ├── app/                  # Next.js App Router
│   │   │   ├── layout.tsx
│   │   │   ├── page.tsx          # Main chat page
│   │   │   ├── api/              # Optional API routes
│   │   │   └── components/
│   │   │       ├── Chat.tsx      # Chat interface
│   │   │       ├── VoiceInput.tsx
│   │   │       ├── VoiceOutput.tsx
│   │   │       └── Avatar.tsx    # Video avatar (future)
│   │   ├── lib/
│   │   │   ├── api.ts            # API client
│   │   │   └── audio.ts          # Web Audio utils
│   │   ├── public/
│   │   ├── package.json
│   │   └── next.config.js
│   │
│   ├── data/
│   │   ├── resume/               # Source files
│   │   │   └── Karan_Agarwal_Test_Architect_SVP.docx
│   │   └── knowledge/            # Processed chunks
│   │
│   ├── scripts/
│   │   ├── ingest.py             # Run ingestion
│   │   └── setup_ollama.sh       # Install Ollama
│   │
│   ├── README.md
│   └── docker-compose.yml        # Optional: local dev
│
└── Resume/                       # Original resume folder
    └── Karan_Agarwal_Test_Architect_SVP.docx
```

## Key Files Overview

### Backend Entry Point (`backend/app/main.py`)
- FastAPI app initialization
- CORS, rate limiting middleware
- Route registration

### RAG Service (`backend/app/services/rag.py`)
- Vector DB queries
- Context retrieval
- Hybrid search (semantic + keyword)

### LLM Service (`backend/app/services/llm.py`)
- Ollama client
- Prompt construction
- Response generation

### Ingestion Pipeline (`backend/ingestion/`)
- Parse resume → chunks
- Generate embeddings
- Index to ChromaDB

### Frontend (`frontend/app/page.tsx`)
- Main chat interface
- Voice input/output
- Real-time updates

## Environment Variables

```bash
# Backend (.env)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b
CHROMA_DB_PATH=./data/chroma_db
OPENAI_API_KEY=sk-...  # Optional: for Whisper API
DATABASE_URL=sqlite:///./data/app.db

# Frontend (.env.local)
NEXT_PUBLIC_API_URL=http://localhost:8000
```

