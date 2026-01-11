import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary as music
import requests
from gtts import gTTS
import os
import pygame

recognizer = sr.Recognizer()
ttxs = pyttsx3.init()
apiKey = '2fd24c97b6ca401fba6e94432d63ff24'
url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={apiKey}"
articleList = []

def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load('temp.mp3')

    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove('temp.mp3')

# def wakeJarvis(hear: str):
#     speak(hear)
    # ttxs.stop()

def processCommand(c):
    print(f"Command: {c}")
    if "open google" in c.lower():
        webbrowser.open('https://google.com')
    elif("open facebook" in c.lower()):
        webbrowser.open('https://facebook.com')
    elif c.lower().__contains__("play"):
        song = c.lower().split(" ")[1]
        link = music.music[song]
        webbrowser.open(link)
    elif c.lower().__contains__("open news"):
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            # print(f"All Data: {data}")
            articleList = data['articles']
            # print(f"All Data: {articleList}")
            index = 0
            for i in articleList:
                index += 1
                speak(f"{index}. {i['title']}\n{i['description']}")
    else:
        pass


if __name__ == "__main__":
    speak("Initializing Jarvis...")
    print("Recognizing...")
    try:
        with sr.Microphone() as source:
          print("Listening...")
          audio = recognizer.listen(source, timeout=2, phrase_time_limit=1,)
          word = recognizer.recognize_google(audio)
        if(word.lower() == "jarvis"):
            speak("Yes Sir")
            with sr.Microphone() as src:
                audio = recognizer.listen(src)
                command = recognizer.recognize_google(audio)
                processCommand(command)
        # print(f"Your Command is: {command}")
    # except sr.UnknownValueError as unknownError:
    except Exception as e:
        print("Error; {0}".format(e))
    
