"""Text-to-Speech service using Coqui TTS."""
import io
from typing import Optional

# Optional TTS import - service will work without it
try:
    from TTS.api import TTS
    TTS_AVAILABLE = True
except (ImportError, TypeError, SyntaxError) as e:
    # Handle import errors and Python version compatibility issues
    TTS = None
    TTS_AVAILABLE = False
    import sys
    if sys.version_info < (3, 10):
        # TTS has compatibility issues with Python < 3.10
        pass


class TTSService:
    """Text-to-Speech service using Coqui TTS."""
    
    def __init__(self, model_name: str = "tts_models/en/ljspeech/tacotron2-DDC"):
        """
        Initialize TTS service.
        
        Args:
            model_name: Coqui TTS model name
        """
        self.model_name = model_name
        self.tts = None
        self._load_model()
    
    def _load_model(self):
        """Lazy load TTS model."""
        if not TTS_AVAILABLE:
            import sys
            if sys.version_info < (3, 10):
                print("Warning: TTS requires Python 3.10+. Current version:", sys.version)
                print("TTS will not be available. Upgrade Python or use OpenAI TTS API.")
            else:
                print("Warning: TTS package not installed. TTS will not be available.")
                print("Install with: pip install TTS")
            self.tts = None
            return
        
        if self.tts is None:
            try:
                self.tts = TTS(model_name=self.model_name)
            except Exception as e:
                print(f"Warning: Could not load TTS model {self.model_name}: {e}")
                print("TTS will not be available.")
                self.tts = None
    
    def synthesize(self, text: str, output_path: Optional[str] = None) -> bytes:
        """
        Synthesize speech from text.
        
        Args:
            text: Text to convert to speech
            output_path: Optional path to save audio file
            
        Returns:
            Audio bytes (WAV format)
        """
        if not self.tts:
            raise RuntimeError("TTS model not loaded. Check installation.")
        
        if output_path:
            # Save to file
            self.tts.tts_to_file(text=text, file_path=output_path)
            with open(output_path, 'rb') as f:
                return f.read()
        else:
            # Generate to bytes
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                tmp_path = tmp_file.name
            
            try:
                self.tts.tts_to_file(text=text, file_path=tmp_path)
                with open(tmp_path, 'rb') as f:
                    audio_bytes = f.read()
                return audio_bytes
            finally:
                import os
                if os.path.exists(tmp_path):
                    os.unlink(tmp_path)
    
    def is_available(self) -> bool:
        """Check if TTS is available."""
        return self.tts is not None

