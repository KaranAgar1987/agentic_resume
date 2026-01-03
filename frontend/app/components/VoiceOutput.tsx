'use client';

import { useState, useEffect } from 'react';

interface VoiceOutputProps {
  text: string;
  autoPlay?: boolean;
}

export default function VoiceOutput({ text, autoPlay = false }: VoiceOutputProps) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [synth, setSynth] = useState<SpeechSynthesis | null>(null);
  const [utterance, setUtterance] = useState<SpeechSynthesisUtterance | null>(null);

  useEffect(() => {
    // Check if browser supports Web Speech API
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      const synthesis = window.speechSynthesis;
      setSynth(synthesis);
      
      // Load voices (some browsers need this)
      if (synthesis.getVoices().length === 0) {
        synthesis.addEventListener('voiceschanged', () => {
          console.log('Voices loaded:', synthesis.getVoices().length);
        }, { once: true });
      } else {
        console.log('Voices available:', synthesis.getVoices().length);
      }
    } else {
      console.warn('Speech synthesis not supported in this browser');
    }
  }, []);

  useEffect(() => {
    // Cleanup on unmount
    return () => {
      if (synth && utterance) {
        synth.cancel();
      }
    };
  }, [synth, utterance]);

  const handlePlay = () => {
    console.log('handlePlay called', { isPlaying, hasSynth: !!synth, hasText: !!text, textLength: text?.length, speaking: synth?.speaking, pending: synth?.pending });
    
    if (isPlaying || !synth || !text) {
      console.log('handlePlay early return', { isPlaying, hasSynth: !!synth, hasText: !!text });
      return;
    }

    try {
      // Only cancel if something is actually speaking or pending
      if (synth.speaking || synth.pending) {
        console.log('Canceling existing speech before starting new one');
        synth.cancel();
        // Small delay to let cancel complete
        setTimeout(() => {
          startSpeech();
        }, 150);
      } else {
        // No existing speech, start immediately
        startSpeech();
      }
    } catch (error) {
      console.error('Error in handlePlay:', error);
      setIsPlaying(false);
      alert(`Error playing audio: ${error instanceof Error ? error.message : 'Unknown error'}`);
    }
  };

  const startSpeech = () => {
    if (!synth || !text) {
      console.log('startSpeech: missing synth or text');
      return;
    }
    
    console.log('Starting speech synthesis');
    
    // Create utterance immediately (browsers require direct user interaction)
    const newUtterance = new SpeechSynthesisUtterance(text.trim());
    
    // Configure voice settings
    newUtterance.rate = 1.0;
    newUtterance.pitch = 1.0;
    newUtterance.volume = 1.0;
    
    // Try to get a good voice
    const voices = synth.getVoices();
    if (voices.length > 0) {
      const preferredVoice = voices.find(voice => 
        voice.lang.startsWith('en') && (voice.name.includes('Male') || voice.name.includes('Daniel') || voice.name.includes('Alex'))
      ) || voices.find(voice => voice.lang.startsWith('en-US') || voice.lang.startsWith('en-GB'))
      || voices.find(voice => voice.lang.startsWith('en'));
      
      if (preferredVoice) {
        newUtterance.voice = preferredVoice;
        console.log('Using voice:', preferredVoice.name);
      }
    }
    
    newUtterance.onstart = () => {
      console.log('Speech started successfully');
      setIsPlaying(true);
    };
    newUtterance.onend = () => {
      console.log('Speech ended');
      setIsPlaying(false);
      setUtterance(null);
    };
    newUtterance.onerror = (error) => {
      console.error('Speech synthesis error:', error, error.error);
      setIsPlaying(false);
      setUtterance(null);
      
      // Don't show alert for "canceled" errors (user might have clicked stop)
      if (error.error === 'canceled') {
        console.log('Speech was canceled (this is normal if user clicked stop)');
        return;
      }
      
      // Provide specific error messages
      let errorMsg = 'Could not play audio. ';
      if (error.error === 'not-allowed') {
        errorMsg += 'Speech synthesis is blocked. Please allow audio in your browser settings.';
      } else if (error.error === 'synthesis-failed') {
        errorMsg += 'Speech synthesis failed. Please try again.';
      } else if (error.error === 'synthesis-unavailable') {
        errorMsg += 'Speech synthesis is not available. Please use Chrome, Firefox, or Safari.';
      } else if (error.error === 'network') {
        errorMsg += 'Network error. Please check your connection.';
      } else {
        errorMsg += `Error: ${error.error || 'Unknown error'}. Please check browser console for details.`;
      }
      alert(errorMsg);
    };

    setUtterance(newUtterance);
    console.log('Calling synth.speak() with text:', text.substring(0, 50) + '...');
    synth.speak(newUtterance);
    
    // Fallback: check if speech started (some browsers don't fire onstart immediately)
    setTimeout(() => {
      if (synth.speaking && !isPlaying) {
        console.log('Speech is playing but onstart not fired - setting state manually');
        setIsPlaying(true);
      } else if (!synth.speaking && !isPlaying) {
        console.warn('Speech may not have started. synth.speaking:', synth.speaking, 'synth.pending:', synth.pending);
      }
    }, 200);
  };

  const handleStop = () => {
    if (synth) {
      synth.cancel();
      setIsPlaying(false);
    }
  };

  // Auto-play if enabled
  useEffect(() => {
    if (autoPlay && text && synth && !isPlaying) {
      handlePlay();
    }
  }, [autoPlay, text, synth]);

  if (!text || !synth) return null;

  return (
    <button
      onClick={(e) => {
        e.preventDefault();
        e.stopPropagation();
        console.log('Play button clicked', { isPlaying });
        if (isPlaying) {
          handleStop();
        } else {
          handlePlay();
        }
      }}
      onMouseDown={(e) => {
        e.stopPropagation();
      }}
      type="button"
      className="px-3 py-1 text-sm bg-blue-100 dark:bg-blue-900/30 text-blue-700 dark:text-blue-300 rounded hover:bg-blue-200 dark:hover:bg-blue-900/50 disabled:bg-gray-200 dark:disabled:bg-gray-700 disabled:text-gray-500 transition-colors cursor-pointer z-10 relative"
      title={isPlaying ? 'Stop audio' : 'Play audio response'}
    >
      {isPlaying ? '⏸️ Stop' : '🔊 Play'}
    </button>
  );
}
