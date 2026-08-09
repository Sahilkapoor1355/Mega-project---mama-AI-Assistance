# put your OpenAI API key here
api_key="YOUR_API_KEY"


import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "6379d89b39d94d4ca2ff161e2b471fd1"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

    pygame.init()
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load("temp.mp3")

    # Play it
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()

    os.remove("temp.mp3")
    os.remove

def aiProcess(command):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key="YOUR_API_KEY",
        )

# First API call with reasoning
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            
                {"role": "user", "content": command}
            ],
        extra_body={"reasoning": {"enabled": True}}
    )

# Extract the assistant message with reasoning_details
    return(response.choices[0].message.content)

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com") 
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country={newsapi}")
        if r.status_code == 200:
            # parse the JSON response
            data = r.json()

            # extract the articles
            articles = data.get('articles', [])

            # speaak the articlies
            for article in articles:
                speak(article['title'])
    else:
        # let OpenAI handel the request
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    speak("Initializing mama....")
    while True:
        # listen for the wake word "Mama"
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        print("Recognizing.....")
        try:
            with sr.Microphone() as source:
                print("listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            print(f"You said: {word}")

            if word.lower().strip() == "mama":
                speak("Yes?")
                # listen for command
                with sr.Microphone() as source:
                    print("mama Active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("error; {0}".format(e))