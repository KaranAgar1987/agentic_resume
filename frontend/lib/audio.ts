/**
 * Audio utilities for voice input/output
 */

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export async function transcribeAudio(audioBlob: Blob): Promise<string> {
  const formData = new FormData();
  formData.append('audio', audioBlob, 'recording.webm');

  const response = await fetch(`${API_URL}/api/voice/transcribe`, {
    method: 'POST',
    body: formData,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Transcription failed' }));
    throw new Error(error.detail || 'Transcription failed');
  }

  const data = await response.json();
  return data.text;
}

/**
 * Synthesize speech using backend TTS (if available) or browser TTS
 * Note: Backend TTS may not be available due to Python version requirements
 */
export async function synthesizeSpeech(text: string): Promise<Blob> {
  // Try backend first, fallback to browser TTS
  try {
    const response = await fetch(`${API_URL}/api/voice/synthesize`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ text }),
    });

    if (response.ok) {
      return response.blob();
    }
  } catch (error) {
    console.warn('Backend TTS not available, using browser TTS:', error);
  }

  // Fallback: Browser TTS is handled in VoiceOutput component
  throw new Error('Backend TTS not available. Using browser TTS instead.');
}

export function playAudio(audioBlob: Blob): Promise<void> {
  return new Promise((resolve, reject) => {
    const audio = new Audio();
    const url = URL.createObjectURL(audioBlob);

    audio.src = url;
    audio.onended = () => {
      URL.revokeObjectURL(url);
      resolve();
    };
    audio.onerror = (error) => {
      URL.revokeObjectURL(url);
      reject(error);
    };

    audio.play().catch(reject);
  });
}

