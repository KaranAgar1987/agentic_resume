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
      setSynth(window.speechSynthesis);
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
    if (isPlaying || !synth || !text) return;

    // Cancel any ongoing speech
    synth.cancel();

    const newUtterance = new SpeechSynthesisUtterance(text);
    
    newUtterance.onstart = () => setIsPlaying(true);
    newUtterance.onend = () => setIsPlaying(false);
    newUtterance.onerror = (error) => {
      console.error('Speech synthesis error:', error);
      setIsPlaying(false);
      alert('Could not play audio. Please check browser settings.');
    };

    setUtterance(newUtterance);
    synth.speak(newUtterance);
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
      onClick={isPlaying ? handleStop : handlePlay}
      className="px-3 py-1 text-sm bg-blue-100 text-blue-700 rounded hover:bg-blue-200 disabled:bg-gray-200 disabled:text-gray-500 transition-colors"
      title={isPlaying ? 'Stop audio' : 'Play audio response'}
    >
      {isPlaying ? '⏸️ Stop' : '🔊 Play'}
    </button>
  );
}

