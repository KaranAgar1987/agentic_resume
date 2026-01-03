'use client';

import { useState } from 'react';
import { transcribeAudio } from '@/lib/audio';

export default function VoiceTest() {
  const [status, setStatus] = useState<string>('Ready to test');
  const [transcription, setTranscription] = useState<string>('');

  const testVoiceInput = async () => {
    try {
      setStatus('Requesting microphone...');
      
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      const chunks: Blob[] = [];

      mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) chunks.push(e.data);
      };

      return new Promise<void>((resolve, reject) => {
        mediaRecorder.onstop = async () => {
          try {
            setStatus('Transcribing...');
            const blob = new Blob(chunks, { type: 'audio/webm' });
            const text = await transcribeAudio(blob);
            setTranscription(text);
            setStatus('Success!');
            resolve();
          } catch (error) {
            setStatus(`Error: ${error instanceof Error ? error.message : 'Unknown'}`);
            reject(error);
          } finally {
            stream.getTracks().forEach(t => t.stop());
          }
        };

        mediaRecorder.start();
        setStatus('Recording... (click again to stop)');
        
        setTimeout(() => {
          if (mediaRecorder.state === 'recording') {
            mediaRecorder.stop();
          }
        }, 5000); // Auto-stop after 5 seconds
      });
    } catch (error) {
      setStatus(`Error: ${error instanceof Error ? error.message : 'Unknown'}`);
    }
  };

  const testVoiceOutput = () => {
    const synth = window.speechSynthesis;
    if (!synth) {
      setStatus('Speech synthesis not available');
      return;
    }

    const utterance = new SpeechSynthesisUtterance('Hello, this is a test of voice output.');
    utterance.onstart = () => setStatus('Playing...');
    utterance.onend = () => setStatus('Finished playing');
    utterance.onerror = (e) => setStatus(`Error: ${e.error}`);
    
    synth.speak(utterance);
  };

  return (
    <div className="p-4 bg-yellow-100 dark:bg-yellow-900/20 rounded-lg mb-4">
      <h3 className="font-bold mb-2">Voice Test</h3>
      <div className="space-y-2">
        <button onClick={testVoiceInput} className="px-4 py-2 bg-blue-600 text-white rounded">
          Test Voice Input
        </button>
        <button onClick={testVoiceOutput} className="px-4 py-2 bg-green-600 text-white rounded ml-2">
          Test Voice Output
        </button>
        <p className="text-sm">Status: {status}</p>
        {transcription && <p className="text-sm">Transcription: {transcription}</p>}
      </div>
    </div>
  );
}

