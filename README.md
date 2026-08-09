Mama - AI Voice Assistant

Mama is a Python-based voice assistant that listens for a wake word ("Mama") and responds to spoken commands. It can open websites, play music, read out the latest news, and hold general conversations using an AI language model.

Features
🗣️ Wake Word Detection — Listens passively and activates only when it hears "Mama"
🌐 Website Shortcuts — Opens Google, Facebook, YouTube, and LinkedIn on command
🎵 Music Playback — Plays songs from a local music library (musiclibrary.py)
📰 News Headlines — Fetches and reads out top headlines using NewsAPI
🤖 AI Conversations — Falls back to an AI model (via OpenRouter) for open-ended queries
🔊 Text-to-Speech — Uses gTTS + pygame for natural-sounding speech output (with an offline pyttsx3 fallback)
How It Works
The assistant continuously listens to the microphone in short bursts.
When it recognizes the word "Mama", it responds with "Yes?" and starts actively listening for a command.
The command is matched against a set of predefined actions (open site, play song, get news).
If no match is found, the command is sent to an AI model for a generated response.
The response is converted to speech and played back through the speakers.
Requirements

Install the required dependencies:

bash
pip install SpeechRecognition pyttsx3 requests openai gTTS pygame pyaudio

Note: pyaudio may require additional system-level dependencies:

Windows: pip install pipwin && pipwin install pyaudio
macOS: brew install portaudio && pip install pyaudio
Linux: sudo apt-get install python3-pyaudio or sudo apt-get install portaudio19-dev before pip install pyaudio
Setup
Clone/download the project files.
Create a musiclibrary.py file in the same directory with a dictionary mapping song names to URLs:
python
   music = {
       "song1": "https://open.spotify.com/track/...",
       "song2": "https://www.youtube.com/watch?v=...",
   }
Set up your API keys. For security, avoid hardcoding keys directly in the script — use environment variables instead:
bash
   export NEWS_API_KEY="your_newsapi_key"
   export OPENROUTER_API_KEY="your_openrouter_key"

Then update the script to read them with os.environ.get("NEWS_API_KEY") etc.

Get your API keys:
NewsAPI — free tier available for headlines
OpenRouter — for AI-powered conversation fallback
Usage

Run the script:

bash
python mama.py

Once running:

Say "Mama" to activate the assistant
Wait for the "Yes?" response
Speak your command, for example:
"Open YouTube"
"Play song1"
"What's the news?"
Any general question (handled by AI)

Press Ctrl+C to stop the assistant.

Example Commands
Command	Action
"Open Google"	Opens Google in the default browser
"Open YouTube"	Opens YouTube
"Play [song name]"	Plays the song from musiclibrary.py
"News"	Reads out top news headlines
Anything else	Sent to the AI for a response
Known Issues / Improvement Ideas
The NewsAPI request URL currently passes the API key as the country parameter — this should be corrected to use the apiKey parameter and a valid country code (e.g. us).
API keys should be moved out of source code and into environment variables or a .env file for security.
Error handling around microphone timeouts and unrecognized speech could be made more user-friendly.
Consider adding a requirements.txt file to simplify setup.
