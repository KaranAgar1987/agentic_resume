'use client';

import { useState } from 'react';

export default function TestMicPage() {
  const [status, setStatus] = useState<string>('Click to test');
  const [error, setError] = useState<string>('');

  const testMicrophone = async () => {
    setStatus('Testing...');
    setError('');

    try {
      // Check if API is available
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        setError('❌ Your browser does not support microphone access. Use Chrome, Firefox, or Safari.');
        setStatus('Failed');
        return;
      }

      // Request microphone access
      const stream = await navigator.mediaDevices.getUserMedia({ 
        audio: {
          echoCancellation: true,
          noiseSuppression: true
        }
      });

      // Check if we got a stream
      if (stream && stream.getAudioTracks().length > 0) {
        const track = stream.getAudioTracks()[0];
        setStatus(`✅ SUCCESS! Microphone: ${track.label || 'Unknown device'}`);
        
        // Stop the stream
        stream.getTracks().forEach(track => track.stop());
      } else {
        setError('❌ No audio tracks found in stream');
        setStatus('Failed');
      }
    } catch (err: any) {
      setStatus('Failed');
      
      let errorMsg = '';
      switch (err.name) {
        case 'NotAllowedError':
        case 'PermissionDeniedError':
          errorMsg = '❌ Permission Denied\n\nSteps to fix:\n1. Check macOS System Preferences → Security & Privacy → Microphone\n2. Enable your browser\n3. Refresh this page\n4. Click "Allow" when browser asks';
          break;
        case 'NotFoundError':
        case 'DevicesNotFoundError':
          errorMsg = '❌ No microphone found\n\nConnect a microphone and try again.';
          break;
        case 'NotReadableError':
        case 'TrackStartError':
          errorMsg = '❌ Microphone in use\n\nClose other apps using the microphone.';
          break;
        case 'OverconstrainedError':
          errorMsg = '❌ Microphone constraints not supported\n\nTry a different browser.';
          break;
        default:
          errorMsg = `❌ Error: ${err.name}\n${err.message}`;
      }
      setError(errorMsg);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="bg-white rounded-lg shadow-lg p-8 max-w-md w-full">
        <h1 className="text-2xl font-bold mb-4">Microphone Permission Test</h1>
        
        <button
          onClick={testMicrophone}
          className="w-full px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 mb-4"
        >
          Test Microphone Access
        </button>

        <div className="bg-gray-100 p-4 rounded-lg mb-4">
          <p className="font-semibold">Status:</p>
          <p className="text-lg">{status}</p>
        </div>

        {error && (
          <div className="bg-red-50 border border-red-200 p-4 rounded-lg">
            <p className="font-semibold text-red-800">Error Details:</p>
            <pre className="text-sm text-red-700 mt-2 whitespace-pre-wrap">{error}</pre>
          </div>
        )}

        <div className="mt-6 text-sm text-gray-600">
          <p className="font-semibold mb-2">Quick Fixes:</p>
          <ol className="list-decimal list-inside space-y-1">
            <li>Enable browser in macOS System Preferences → Microphone</li>
            <li>Refresh this page (Cmd+R)</li>
            <li>Click "Allow" when browser prompts</li>
            <li>Try a different browser (Chrome recommended)</li>
          </ol>
        </div>
      </div>
    </div>
  );
}

