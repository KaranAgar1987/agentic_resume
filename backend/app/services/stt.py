"""Speech-to-Text service using Whisper."""
import os
import tempfile
from typing import Optional
import whisper
from app.config import settings


class STTService:
    """Speech-to-Text service using OpenAI Whisper."""
    
    def __init__(self):
        """Initialize STT service."""
        self.model = None
        self.use_api = bool(settings.openai_api_key)
    
    def _load_model(self):
        """Lazy load Whisper model."""
        if self.model is None and not self.use_api:
            try:
                # Load base model (smaller, faster)
                # This will download the model on first use (~139MB)
                print("Loading Whisper model (this may take a moment on first use)...")
                self.model = whisper.load_model("base")
                print("Whisper model loaded successfully")
            except Exception as e:
                raise RuntimeError(f"Failed to load Whisper model: {str(e)}. Make sure whisper is installed: pip install openai-whisper")
    
    def transcribe_file(self, audio_file_path: str, language: Optional[str] = None) -> str:
        """
        Transcribe audio file to text.
        
        Args:
            audio_file_path: Path to audio file
            language: Optional language code (e.g., 'en')
            
        Returns:
            Transcribed text
        """
        if self.use_api:
            # Use OpenAI Whisper API
            try:
                from openai import OpenAI
                client = OpenAI(api_key=settings.openai_api_key)
                
                with open(audio_file_path, 'rb') as audio_file:
                    transcript = client.audio.transcriptions.create(
                        model="whisper-1",
                        file=audio_file,
                        language=language
                    )
                return transcript.text
            except ImportError:
                raise RuntimeError("OpenAI package not installed. Install with: pip install openai")
        else:
            # Use local Whisper
            self._load_model()
            result = self.model.transcribe(audio_file_path, language=language)
            return result['text'].strip()
    
    def transcribe_bytes(self, audio_bytes: bytes, language: Optional[str] = None) -> str:
        """
        Transcribe audio bytes to text.
        
        Args:
            audio_bytes: Audio file bytes
            language: Optional language code
            
        Returns:
            Transcribed text
        """
        if not audio_bytes or len(audio_bytes) == 0:
            raise ValueError("Audio bytes are empty")
        
        # Save to temporary file - try different formats
        import mimetypes
        suffix = '.webm'  # Default for WebM from browser
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
            tmp_file.write(audio_bytes)
            tmp_path = tmp_file.name
        
        try:
            return self.transcribe_file(tmp_path, language)
        except Exception as e:
            # If WebM fails, try converting or using different format
            raise RuntimeError(f"Failed to transcribe audio: {str(e)}")
        finally:
            # Clean up temp file
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)

