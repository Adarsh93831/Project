import { useState } from 'react'
import './index.css'

function App() {
  const [text, setText] = useState('')
  const [loading, setLoading] = useState(false)
  const [audioUrl, setAudioUrl] = useState(null)
  const [emotionData, setEmotionData] = useState(null)

  const handleGenerate = async () => {
    if (!text) return;
    
    setLoading(true);
    setAudioUrl(null);
    setEmotionData(null);

    try {
      const response = await fetch('http://localhost:8000/api/synthesize', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });

      if (!response.ok) {
        throw new Error('Failed to generate audio');
      }

      const emotion = response.headers.get('x-emotion') || 'Unknown';
      const intensity = response.headers.get('x-intensity') || '0';
      setEmotionData({ emotion, intensity: parseFloat(intensity).toFixed(2) });

      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      setAudioUrl(url);
    } catch (error) {
      console.error(error);
      alert("Error generating audio. Is the backend running?");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="container">
      <h1>The Empathy Engine</h1>
      <p>Enter text below, and our AI will detect the emotion and modulate the vocal output accordingly.</p>
      
      <textarea 
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Type something here... e.g., 'This is the best incredible news ever!' or 'I am very frustrated with this service.'"
        rows={5}
      />
      
      <button onClick={handleGenerate} disabled={loading || !text}>
        {loading ? "Synthesizing..." : "Generate Emotive Audio"}
      </button>

      {emotionData && (
        <div className="results">
          <h3>Analysis Results</h3>
          <p><strong>Detected Emotion:</strong> <span className={emotionData.emotion}>{emotionData.emotion}</span></p>
          <p><strong>Intensity Score:</strong> {emotionData.intensity}</p>
        </div>
      )}

      {audioUrl && (
        <div className="audio-player">
          <h3>Audio Output</h3>
          <audio controls src={audioUrl} autoPlay>
            Your browser does not support the audio element.
          </audio>
        </div>
      )}
    </div>
  )
}

export default App
