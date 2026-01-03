# Tech Stack Decision Matrix

## LLM Choice: Ollama (Llama 3.1) vs OpenAI

| Criteria | Ollama (Llama 3.1 8B) | OpenAI GPT-4 | Winner |
|----------|------------------------|--------------|--------|
| **Cost** | FREE (local) | $0.03/1K tokens | ✅ Ollama |
| **Privacy** | 100% local, no data leaves | Data sent to OpenAI | ✅ Ollama |
| **Latency** | ~1-2s (local) | ~2-3s (network) | ✅ Ollama |
| **Quality** | Good for Q&A, context-aware | Excellent, more nuanced | OpenAI |
| **Setup** | One command install | API key only | ✅ Ollama |
| **Context Window** | 8K tokens | 128K tokens | OpenAI |
| **Use Case Fit** | ✅ Perfect for resume Q&A | Overkill for this | ✅ Ollama |

**Decision: Start with Ollama, fallback to OpenAI if quality issues**

---

## Vector DB: ChromaDB vs Pinecone vs FAISS

| Criteria | ChromaDB | Pinecone | FAISS |
|----------|----------|----------|-------|
| **Cost** | FREE | $70/month (starter) | FREE |
| **Setup** | Python library, local | Cloud service | Python library |
| **Scalability** | Good for single user | Excellent | Good |
| **Ease of Use** | Very easy | Easy (API) | Medium (manual) |
| **Persistence** | Built-in | Cloud managed | Manual |

**Decision: ChromaDB (simple, free, sufficient for MVP)**

---

## TTS: Coqui TTS vs ElevenLabs

| Criteria | Coqui TTS | ElevenLabs |
|----------|-----------|------------|
| **Cost** | FREE | $5/month (10K chars) |
| **Quality** | Good | Excellent (human-like) |
| **Voice Options** | Limited | Many, customizable |
| **Setup** | Local install | API |
| **Latency** | ~1-2s (local) | ~1s (API) |

**Decision: Start with Coqui, upgrade to ElevenLabs if quality needed**

---

## Frontend: Next.js vs React (Vite)

| Criteria | Next.js | React + Vite |
|----------|---------|-------------|
| **SSR/SEO** | ✅ Built-in | Manual setup |
| **Deployment** | Vercel (zero config) | Manual |
| **Performance** | Excellent | Excellent |
| **Learning Curve** | Slightly steeper | Simpler |
| **Use Case** | ✅ Public URL, SEO important | Internal tools |

**Decision: Next.js (better for public-facing app)**

---

## Backend: FastAPI vs Node.js

| Criteria | FastAPI | Node.js (Express) |
|----------|---------|-------------------|
| **AI/ML Libraries** | ✅ Excellent (Python) | Limited |
| **Async Support** | ✅ Native | Good (but manual) |
| **Type Safety** | ✅ Built-in | TypeScript needed |
| **Ecosystem** | ✅ LangChain, transformers | Limited AI tools |
| **Performance** | Excellent | Excellent |

**Decision: FastAPI (better AI/ML integration)**

---

## Final Stack Summary

```
Frontend:     Next.js 14 (App Router)
Backend:      FastAPI (Python 3.11+)
LLM:          Ollama + Llama 3.1 8B
Vector DB:    ChromaDB
STT:          OpenAI Whisper (local or API)
TTS:          Coqui TTS (local)
Metadata DB:  SQLite (→ PostgreSQL later)
Deployment:   Vercel (frontend) + Railway (backend)
```

**Total Monthly Cost: $0 (MVP) → ~$5-10 (with ElevenLabs upgrade)**

