"""Speech-to-Text service using Whisper."""
import os
import tempfile
from typing import Optional
import whisper
from app.config import settings

try:
    from pydub import AudioSegment
    PYDUB_AVAILABLE = True
except ImportError:
    PYDUB_AVAILABLE = False
    print("Warning: pydub not available. Audio format conversion may not work.")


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
        
        # Save to temporary file - WebM from browser
        webm_path = None
        wav_path = None
        
        try:
            # Validate audio bytes
            if len(audio_bytes) < 100:
                raise ValueError(f"Audio file too small: {len(audio_bytes)} bytes. Minimum 100 bytes required.")
            
            # Save WebM file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.webm') as tmp_file:
                tmp_file.write(audio_bytes)
                tmp_file.flush()  # Ensure data is written
                os.fsync(tmp_file.fileno())  # Force write to disk
                webm_path = tmp_file.name
            
            # Verify file was written correctly
            if not os.path.exists(webm_path) or os.path.getsize(webm_path) != len(audio_bytes):
                raise ValueError(f"Failed to write audio file correctly. Expected {len(audio_bytes)} bytes.")
            
            print(f"Saved audio file: {webm_path} ({len(audio_bytes)} bytes)")
            
            # Always convert WebM to WAV for OpenAI API (more reliable)
            # For local Whisper, try direct first, then convert if needed
            if self.use_api:
                # OpenAI API: Always convert to WAV for better compatibility
                if PYDUB_AVAILABLE:
                    try:
                        print("Converting WebM to WAV for OpenAI API...")
                        # Verify WebM file is readable before conversion
                        file_size = os.path.getsize(webm_path)
                        if file_size < 100:
                            raise ValueError(f"WebM file too small: {file_size} bytes")
                        
                        audio = AudioSegment.from_file(webm_path, format="webm")
                        
                        # Check if audio has content
                        if len(audio) < 100:  # Less than 100ms
                            raise ValueError(f"Audio duration too short: {len(audio)}ms")
                        
                        wav_path = webm_path.replace('.webm', '.wav')
                        # Export as WAV (16kHz, mono - optimal for speech recognition)
                        audio.export(wav_path, format="wav", parameters=["-ar", "16000", "-ac", "1"])
                        
                        # Verify WAV file was created
                        if not os.path.exists(wav_path) or os.path.getsize(wav_path) < 100:
                            raise ValueError(f"WAV conversion failed or file too small: {os.path.getsize(wav_path) if os.path.exists(wav_path) else 0} bytes")
                        
                        print(f"✓ Converted WebM to WAV: {wav_path} ({os.path.getsize(wav_path)} bytes, {len(audio)}ms)")
                        return self.transcribe_file(wav_path, language)
                    except Exception as conv_error:
                        print(f"❌ Audio conversion failed: {conv_error}")
                        import traceback
                        traceback.print_exc()
                        # Try direct transcription as fallback (unlikely to work but worth trying)
                        try:
                            print("Attempting direct transcription as fallback...")
                            return self.transcribe_file(webm_path, language)
                        except Exception as e:
                            raise RuntimeError(f"Failed to transcribe audio (conversion and direct both failed): {str(e)}")
                else:
                    # No pydub, try direct (may fail with codec issues)
                    try:
                        return self.transcribe_file(webm_path, language)
                    except Exception as e:
                        raise RuntimeError(f"Failed to transcribe audio: {str(e)}. Please install pydub for audio conversion: pip install pydub")
            else:
                # Local Whisper: Try direct first (usually works)
                try:
                    return self.transcribe_file(webm_path, language)
                except Exception as e:
                    # If direct fails, try converting to WAV
                    if PYDUB_AVAILABLE:
                        try:
                            print("Direct transcription failed, converting to WAV...")
                            audio = AudioSegment.from_file(webm_path, format="webm")
                            wav_path = webm_path.replace('.webm', '.wav')
                            audio.export(wav_path, format="wav", parameters=["-ar", "16000", "-ac", "1"])
                            return self.transcribe_file(wav_path, language)
                        except Exception as conv_error2:
                            print(f"Fallback conversion also failed: {conv_error2}")
                            raise RuntimeError(f"Failed to transcribe audio: {str(e)}")
                    else:
                        raise RuntimeError(f"Failed to transcribe audio: {str(e)}")
        finally:
            # Clean up temp files
            if webm_path and os.path.exists(webm_path):
                os.unlink(webm_path)
            if wav_path and os.path.exists(wav_path):
                os.unlink(wav_path)

