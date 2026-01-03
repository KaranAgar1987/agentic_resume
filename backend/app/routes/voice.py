"""Voice routes for STT and TTS."""
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response
from app.services.stt import STTService
from app.services.tts import TTSService
from pydantic import BaseModel

router = APIRouter(prefix="/api/voice", tags=["voice"])

# Initialize services
stt_service = STTService()
tts_service = TTSService()


class SynthesizeRequest(BaseModel):
    """TTS request schema."""
    text: str


@router.post("/transcribe")
async def transcribe_audio(audio: UploadFile = File(...)):
    """
    Transcribe audio to text.
    
    Args:
        audio: Audio file (WAV, WebM, MP3, etc.)
        
    Returns:
        JSON with transcribed text
    """
    # Accept audio files (content-type check is optional since browsers may send different types)
    try:
        # Read audio bytes
        audio_bytes = await audio.read()
        
        if not audio_bytes or len(audio_bytes) == 0:
            raise HTTPException(status_code=400, detail="Audio file is empty")
        
        # Transcribe
        text = stt_service.transcribe_bytes(audio_bytes)
        
        if not text or not text.strip():
            raise HTTPException(status_code=400, detail="No speech detected in audio")
        
        return {"text": text.strip()}
    
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        import traceback
        error_detail = str(e)
        print(f"STT Error: {error_detail}")
        print(traceback.format_exc())
        raise HTTPException(
            status_code=500,
            detail=f"Error transcribing audio: {error_detail}"
        )


@router.post("/synthesize")
async def synthesize_speech(request: SynthesizeRequest):
    """
    Synthesize speech from text.
    
    Args:
        request: Text to synthesize
        
    Returns:
        Audio file (WAV format)
    """
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    if not tts_service.is_available():
        raise HTTPException(
            status_code=503,
            detail="TTS service not available. Check TTS installation."
        )
    
    try:
        # Generate audio
        audio_bytes = tts_service.synthesize(request.text)
        
        return Response(
            content=audio_bytes,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=speech.wav"
            }
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error synthesizing speech: {str(e)}"
        )

