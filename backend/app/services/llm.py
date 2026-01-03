"""LLM service for generating responses using Ollama."""
import json
from typing import Optional
import httpx
from app.config import settings


class LLMService:
    """LLM service using Ollama."""
    
    def __init__(self):
        """Initialize LLM service."""
        self.base_url = settings.ollama_base_url
        self.model = settings.ollama_model
        self.client = httpx.AsyncClient(timeout=60.0)
    
    def _build_prompt(self, context: str, question: str) -> str:
        """
        Build prompt for LLM.
        
        Args:
            context: Retrieved context from RAG
            question: User question
            
        Returns:
            Formatted prompt
        """
        system_prompt = """You are Karan Agarwal, a senior Test Architect and QE leader with extensive experience in building QE organizations and architecting test automation frameworks.

Answer questions in first person, based only on the provided context from Karan's resume. Be professional, confident, and conversational. 

If the answer isn't in the context, politely say "I don't have that specific information in my profile, but I'd be happy to discuss it further."

Keep responses concise but informative, and maintain a natural, conversational tone."""

        prompt = f"""System: {system_prompt}

Context from resume:
{context}

Question: {question}

Answer (in first person as Karan Agarwal):"""
        
        return prompt
    
    async def generate(self, context: str, question: str, stream: bool = False) -> str:
        """
        Generate response using Ollama (with OpenAI fallback).
        
        Args:
            context: Retrieved context from RAG
            question: User question
            stream: Whether to stream the response
            
        Returns:
            Generated response text
        """
        prompt = self._build_prompt(context, question)
        
        # Try Ollama first
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": stream,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_gpu": 0,  # Force CPU mode to avoid Metal issues
                }
            }
            
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120.0  # Longer timeout for CPU mode
            )
            response.raise_for_status()
            
            if stream:
                # Handle streaming (for future use)
                full_response = ""
                async for line in response.aiter_lines():
                    if line:
                        try:
                            data = json.loads(line)
                            if "response" in data:
                                full_response += data["response"]
                            if data.get("done", False):
                                break
                        except json.JSONDecodeError:
                            continue
                return full_response
            else:
                data = response.json()
                return data.get("response", "").strip()
        
        except (httpx.HTTPError, httpx.TimeoutException) as e:
            # Fallback to OpenAI if Ollama fails
            if settings.openai_api_key:
                print(f"Ollama failed ({e}), falling back to OpenAI...")
                return await self._generate_openai(context, question)
            else:
                raise Exception(f"Error calling Ollama API: {e}. Set OPENAI_API_KEY for fallback.")
        except Exception as e:
            # Fallback to OpenAI if Ollama fails
            if settings.openai_api_key:
                print(f"Ollama error ({e}), falling back to OpenAI...")
                return await self._generate_openai(context, question)
            else:
                raise Exception(f"Unexpected error in LLM generation: {e}")
    
    async def _generate_openai(self, context: str, question: str) -> str:
        """Fallback to OpenAI API if Ollama fails."""
        try:
            from openai import OpenAI
            client = OpenAI(api_key=settings.openai_api_key)
            
            system_prompt = """You are Karan Agarwal, a senior Test Architect and QE leader with extensive experience in building QE organizations and architecting test automation frameworks.

Answer questions in first person, based only on the provided context from Karan's resume. Be professional, confident, and conversational. 

If the answer isn't in the context, politely say "I don't have that specific information in my profile, but I'd be happy to discuss it further."

Keep responses concise but informative, and maintain a natural, conversational tone."""
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Context from resume:\n{context}\n\nQuestion: {question}\n\nAnswer (in first person as Karan Agarwal):"}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise Exception(f"Both Ollama and OpenAI failed. OpenAI error: {e}")
    
    async def generate_with_rag(self, rag_service, question: str, n_context: int = 5) -> str:
        """
        Generate response using RAG context.
        
        Args:
            rag_service: RAGService instance
            question: User question
            n_context: Number of context chunks to retrieve
            
        Returns:
            Generated response
        """
        # Retrieve context
        context = rag_service.retrieve_with_context(question, n_results=n_context)
        
        # Prefer OpenAI if available (more reliable), otherwise try Ollama
        if settings.openai_api_key:
            try:
                return await self._generate_openai(context, question)
            except Exception as e:
                print(f"OpenAI failed ({e}), trying Ollama...")
                # Fall through to Ollama
        
        # Generate response with Ollama
        response = await self.generate(context, question)
        
        return response
    
    async def close(self):
        """Close HTTP client."""
        await self.client.aclose()

