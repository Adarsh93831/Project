# The Empathy Engine: Giving AI a Human Voice

Standard Text-to-Speech feels incredibly robotic. It gets the words right, but it completely misses the point of human communication: emotion. I built The Empathy Engine to solve this problem by detecting the sentiment of a text and dynamically adjusting the voice parameters to match.

This project evolved from a simple Python script into a fully integrated full-stack application. It uses a FastAPI backend, a React frontend, and Microsoft's Azure Neural Voices to generate realistic, emotive speech on the fly.

## How it Works

The whole system revolves around a two-step pipeline:

1. **Emotion Detection:** When text is sent to the backend, `vaderSentiment` analyzes it. It looks at the words, the context, and even punctuation to determine if the message is Positive, Negative, or Neutral. It also returns an "intensity" score (e.g., someone who is slightly happy vs. overwhelmingly ecstatic).

2. **Vocal Parameter Modulation:** Once the backend knows the emotion, it configures the Edge TTS engine (`en-US-JennyNeural`). If the message is positive, Jenny speaks slightly faster with a little more pitch to show enthusiasm. If the text is negative (sad or frustrated), she slows down and lowers her pitch, delivering the message with patience and empathy. I kept the modulation subtle—extreme parameter changes just make AI voices sound like a chipmunk!

The generated audio is then streamed back perfectly in-memory directly to the frontend, skipping clunky file writes on the hard drive. 

## The Tech Stack

*   **Backend:** Python with FastAPI. It handles the API routes, sentiment analysis, and streams the Azure Neural TTS audio bytes directly. 
*   **Frontend:** React (bootstrapped with Vite). It provides a clean, responsive UI where you can type your prompts and instantly listen to the resulting audio. 
*   **Core Libraries:**
    *   `vaderSentiment`: For highly nuanced sentiment and intensity detection.
    *   `edge-tts`: Replaced the legacy `pyttsx3` engine for Microsoft's incredibly realistic Azure Neural voices.

## Getting Started

You'll need two terminals to run the system (one for the backend, one for the frontend).

### 1. Launch the Backend Server

Make sure you're in the root folder of the project (`/Prr`).
Install the dependencies, and start `uvicorn`:

```bash
pip install -r requirements.txt
python -m uvicorn api:app --host 0.0.0.0 --port 8000
```
This will start the FastAPI backend on port 8000.

### 2. Launch the Frontend UI

Open your second terminal and navigate to the `frontend` folder:

```bash
cd frontend
npm install
npm run dev
```

Vite will throw up a local link (usually `http://localhost:5173/`). Open that in your browser, type whatever message you want, and listen to the Empathy Engine try and match the feeling behind your words!