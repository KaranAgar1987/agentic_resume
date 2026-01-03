# Agentic Video Resume - Executive Summary

## 🎯 What We're Building

A **public web application** where visitors can interact with an AI agent that represents you (Karan Agarwal). The agent:
- Answers questions about your experience, achievements, and QE expertise
- Speaks in first person ("I have worked on...")
- Supports text and voice interaction
- Learns from common questions to improve responses

**URL**: `https://agentic-karan.vercel.app` (example)

---

## 🏗️ Architecture (Simplified)

```
User → Next.js Frontend → FastAPI Backend → RAG Engine → Vector DB
                                              ↓
                                         Ollama (LLM)
```

**Key Components:**
1. **Frontend**: Chat UI + Voice input/output
2. **Backend**: FastAPI (Python)
3. **RAG Engine**: Retrieves relevant resume chunks
4. **LLM**: Ollama + Llama 3.1 8B (local, free)
5. **Vector DB**: ChromaDB (local, free)
6. **STT/TTS**: Whisper + Coqui TTS

---

## 💰 Cost Analysis

| Component | Cost |
|-----------|------|
| Ollama (LLM) | FREE (local) |
| ChromaDB | FREE (local) |
| Coqui TTS | FREE (local) |
| Whisper | FREE (local) or $0.006/min (API) |
| Vercel (Frontend) | FREE tier |
| Railway (Backend) | FREE tier |
| **Total MVP** | **$0/month** |

**Optional Upgrades:**
- ElevenLabs TTS: $5/month (better voice quality)
- Pinecone: $70/month (if scaling needed)

---

## ⚡ Performance Targets

- **Text Response**: <2 seconds
- **Voice Response**: <4 seconds
- **Uptime**: 99%+
- **Accuracy**: Grounded in resume only (no hallucinations)

---

## 🚀 Implementation Phases

1. **Week 1**: Resume extraction + knowledge base
2. **Week 1-2**: Core agent (RAG + LLM) + text chat
3. **Week 2-3**: Voice integration (STT/TTS)
4. **Week 3-4**: Learning system + polish
5. **Week 4**: Deployment to production

**Total Timeline**: ~4 weeks for MVP

---

## 🔑 Key Decisions

### Why Ollama (Llama 3.1) over OpenAI?
- ✅ FREE (no per-request costs)
- ✅ Privacy (data stays local)
- ✅ Fast (local inference)
- ✅ Sufficient quality for Q&A

### Why ChromaDB over Pinecone?
- ✅ FREE
- ✅ Simple setup
- ✅ Sufficient for single-user knowledge base

### Why FastAPI over Node.js?
- ✅ Better AI/ML library support
- ✅ Native async
- ✅ Type safety built-in

### Why Next.js?
- ✅ Best for public-facing apps
- ✅ SEO-friendly
- ✅ Easy deployment (Vercel)

---

## 📋 What's Included

### Core Features:
- ✅ Text chat interface
- ✅ Voice input/output
- ✅ RAG-based responses (grounded in resume)
- ✅ First-person responses (sounds like you)
- ✅ Learning system (improves over time)
- ✅ Profile update (no code changes)

### Future Enhancements (Designed, Not Implemented):
- Video avatar (talking head)
- Multilingual support
- Calendar booking
- Analytics dashboard

---

## 🎨 User Experience

**Visitor Journey:**
1. Lands on page → Sees chat interface
2. Types or speaks question → "Tell me about your QE experience"
3. Agent responds in first person → "I have 15+ years of experience..."
4. Continues conversation → Natural back-and-forth
5. Feels like talking to you, not a chatbot

---

## 📝 Next Steps

1. **Review & Approve**: Check architecture and tech stack
2. **Start Implementation**: Begin with Phase 1 (resume extraction)
3. **Iterate**: Build → Test → Refine

**Ready to proceed?** Let me know which phase to start with, or if you want any changes to the approach.

