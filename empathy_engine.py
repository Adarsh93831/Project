import pyttsx3
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import argparse

def analyze_emotion(text):
    analyzer = SentimentIntensityAnalyzer()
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

def apply_voice_modulation(engine, emotion, intensity):
    default_rate = 180
    default_volume = 0.8
    
    if emotion == "Positive":
        rate = default_rate + int(70 * intensity)
        volume = min(1.0, default_volume + (0.2 * intensity))
    elif emotion == "Negative":
        rate = default_rate - int(60 * intensity)
        volume = max(0.2, default_volume - (0.4 * intensity))
    else:
        rate = default_rate
        volume = default_volume
        
    print(f"Applying Parameters -> Rate: {rate} words/min, Volume: {volume:.2f}")
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)

def generate_audio(text, output_file="output.wav"):
    emotion, intensity = analyze_emotion(text)
    print(f"Detected Emotion: {emotion} (Intensity Scaling: {intensity:.2f})")
    
    engine = pyttsx3.init()
    apply_voice_modulation(engine, emotion, intensity)
    
    engine.save_to_file(text, output_file)
    engine.runAndWait()
    print(f"Audio successfully saved to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="The Empathy Engine - Emotion-driven Text-to-Speech")
    parser.add_argument("text", type=str, help="Text to convert to expressive speech")
    parser.add_argument("--output", type=str, default="output.wav", help="Output audio file name (e.g., output.wav)")
    
    args = parser.parse_args()
    generate_audio(args.text, args.output)
