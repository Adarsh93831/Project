from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import edge_tts
import asyncio

app = FastAPI(title="The Empathy Engine - API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["x-emotion", "x-intensity"]
)

class TTSRequest(BaseModel):
    text: str

analyzer = SentimentIntensityAnalyzer()

def analyze_emotion(text):
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']
    
    if compound >= 0.05:
        emotion = "Positive"
        intensity = compound
    elif compound <= -0.05:
        emotion = "Negative"
        intensity = abs(compound)
    else:
        emotion = "Neutral"
        intensity = 0.0
        
    return emotion, intensity

def get_voice_parameters(emotion, intensity):
    base_voice = "en-US-JennyNeural"
    
    if emotion == "Positive":
        rate_mod = int(10 * intensity)
        pitch_mod = int(4 * intensity)
        rate = f"+{rate_mod}%"
        pitch = f"+{pitch_mod}Hz"
        volume = "+0%"
    elif emotion == "Negative":
        rate_mod = int(15 * intensity)
        pitch_mod = int(5 * intensity)
        rate = f"-{rate_mod}%"
        pitch = f"-{pitch_mod}Hz"
        volume = "-0%"
    else:
        rate = "+0%"
        pitch = "+0Hz"
        volume = "+0%"
        
    return base_voice, rate, pitch, volume

async def generate_audio_bytes(text, emotion, intensity):
    voice, rate, pitch, volume = get_voice_parameters(emotion, intensity)
    
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=volume)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

@app.post("/api/synthesize")
async def synthesize_speech(request: TTSRequest):
    text = request.text
    
    emotion, intensity = analyze_emotion(text)
    
    try:
        audio_bytes = await generate_audio_bytes(text, emotion, intensity)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    headers = {
        "x-emotion": emotion,
        "x-intensity": str(intensity)
    }

    return Response(content=audio_bytes, media_type="audio/mpeg", headers=headers)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
