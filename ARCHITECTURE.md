# Agentic Video Resume - Architecture Proposal

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (Next.js)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Video Avatar │  │  Chat UI     │  │ Voice Input  │      │
│  │ (Optional)   │  │  (Text)      │  │  (Mic)       │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP/WebSocket
┌───────────────────────────┴─────────────────────────────────┐
│              API Gateway (FastAPI)                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Auth/Rate    │  │  Router      │  │  WebSocket   │      │
│  │ Limiting     │  │              │  │  Handler     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────┴─────────────────────────────────┐
│              Core Services Layer                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ RAG Engine   │  │  LLM Service  │  │  TTS/STT     │      │
│  │ (Retrieval)  │  │  (Orchestr.) │  │  Service     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────┴─────────────────────────────────┐
│              Data Layer                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Vector DB    │  │  Metadata DB  │  │  Learning    │      │
│  │ (Embeddings) │  │  (PostgreSQL)│  │  Store       │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

## 🔄 Request Flow

### Text Query Flow:
1. User types question → Frontend
2. Frontend → API Gateway (rate limit check)
3. API Gateway → RAG Engine (retrieve relevant context)
4. RAG Engine → Vector DB (semantic search)
5. RAG Engine → LLM Service (generate response with context)
6. LLM Service → API Gateway → Frontend
7. Store Q&A pattern (anonymized) for learning

### Voice Query Flow:
1. User speaks → Frontend (Web Audio API)
2. Frontend → STT Service (Whisper API)
3. STT → Text → Follow text flow above
4. Response → TTS Service (generate audio)
5. TTS → Frontend (play audio + optional video sync)

## 📦 Tech Stack Proposal

### Backend: **Python + FastAPI**
**Reasoning:**
- FastAPI: Async support, auto-docs, type safety
- Python: Best ecosystem for ML/AI (LangChain, transformers)
- Easy integration with Whisper, TTS libraries

### LLM: **Ollama (Local) + Llama 3.1 8B**
**Reasoning:**
- ✅ **FREE** (runs locally)
- ✅ **Privacy**: No data sent to external APIs
- ✅ **Cost-effective**: No per-request charges
- ✅ **Sufficient**: 8B model handles Q&A well for resume context
- ✅ **Fast**: Local inference (<2s latency)
- **Fallback**: OpenAI GPT-4 if Ollama underperforms

### Vector Database: **ChromaDB (Local) or FAISS**
**Reasoning:**
- ✅ **FREE** (ChromaDB is open-source, local)
- ✅ **Simple**: Easy setup, Python-native
- ✅ **Sufficient**: For single-user knowledge base
- **Alternative**: Pinecone (if cloud needed later)

### Speech-to-Text: **OpenAI Whisper (via API or local)**
**Reasoning:**
- Best accuracy for professional speech
- Free tier available (local model)
- Supports multiple languages (future-ready)

### Text-to-Speech: **ElevenLabs or Coqui TTS**
**Reasoning:**
- ElevenLabs: Best quality, natural voice (paid)
- Coqui TTS: Free, open-source alternative
- **Recommendation**: Start with Coqui, upgrade if needed

### Frontend: **Next.js 14 (App Router)**
**Reasoning:**
- React ecosystem (familiar)
- SSR/SSG for SEO
- Built-in API routes (optional)
- Great Web Audio API support

### Metadata DB: **SQLite → PostgreSQL**
**Reasoning:**
- SQLite: Start simple (learning patterns, session data)
- PostgreSQL: Scale later if needed
- Use SQLAlchemy ORM

### Deployment: **Vercel (Frontend) + Railway/Render (Backend)**
**Reasoning:**
- Vercel: Best Next.js hosting (free tier)
- Railway/Render: Easy Python deployment, free tier
- **Alternative**: Single VPS (DigitalOcean) for everything

## 🧠 RAG Architecture

### Knowledge Ingestion Pipeline:
```
Resume (DOCX/PDF) 
  → Text Extraction (python-docx / PyPDF2)
  → Chunking (sentence-based, 500 tokens)
  → Embedding (sentence-transformers/all-MiniLM-L6-v2)
  → Store in Vector DB (with metadata: section, date, type)
```

### Retrieval Strategy:
- **Hybrid Search**: Semantic + Keyword (BM25)
- **Re-ranking**: Top 3-5 chunks
- **Context Window**: 2000 tokens (Llama 3.1 context)

### Prompt Engineering:
```
System: "You are Karan Agarwal, a senior Test Architect and QE leader. 
Answer questions in first person, based only on the provided context. 
Be professional, confident, and conversational."

User: [Question]
Context: [Retrieved chunks from resume]
```

## 🎯 Learning & Adaptation

### Pattern Storage:
- Store anonymized Q&A pairs (hash questions, no PII)
- Cluster similar questions (TF-IDF + K-means)
- Track: question frequency, response quality (user feedback)
- **Improve**: Response templates for common questions

### Implementation:
- PostgreSQL table: `qa_patterns` (question_hash, cluster_id, frequency)
- Weekly analysis: Identify top 10 questions
- Manual review: Curate best responses for common questions

## 🔐 Security & Performance

### Security:
- API key management: Environment variables (never commit)
- Rate limiting: 10 requests/min per IP
- CORS: Whitelist frontend domain only

### Performance:
- **Caching**: Redis (frequent questions → cache responses)
- **Async**: All I/O operations (FastAPI async)
- **CDN**: Static assets (Vercel handles this)

## 📊 Monitoring

### Logging:
- Request/response logs (anonymized)
- Latency tracking
- Error tracking (Sentry or similar)

### Metrics:
- Response time (target: <2s text, <4s voice)
- Question types (skills, experience, achievements)
- User engagement (session duration)

## 🚀 Deployment Strategy

### Phase 1: MVP
- Local Ollama + ChromaDB
- Basic chat UI
- Text-only interaction

### Phase 2: Voice
- Add STT/TTS
- Voice input/output

### Phase 3: Avatar (Future)
- Talking head video (D-ID, HeyGen, or custom)
- Lip-sync with TTS audio

## 📝 Data Update Process

### Profile Update Flow:
1. Upload new resume/notes → Admin endpoint
2. Trigger ingestion pipeline
3. Re-embed and update vector DB
4. **No code changes needed** (just file upload)

### Admin Interface (Simple):
- Upload file (DOCX/PDF/Markdown)
- View current knowledge base stats
- Trigger re-indexing

---

## ✅ Next Steps

1. **Validate approach** - Review and approve
2. **Set up project structure** - Initialize repos
3. **Build ingestion pipeline** - Extract resume data
4. **Implement RAG + LLM** - Core agent logic
5. **Build frontend** - Chat UI
6. **Add voice** - STT/TTS integration
7. **Deploy** - Public URL

