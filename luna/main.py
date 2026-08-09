import speech_recognition as sr
import win32com.client
import webbrowser
import datetime
import pygame
import music
from openai import OpenAI,RateLimitError

recognizer=sr.Recognizer()
voice=win32com.client.Dispatch("SAPI.SpVoice")  

pygame.mixer.init()

for v in voice.GetVoices():
    if "Zira" in v.GetDescription():
        voice.Voice = v
        break

def aiprocess(c):
   client=OpenAI(api_key="dummy")
   try :
    response=client.responses.create(model="gpt-5-mini",input=c)
    return response.output_text
   except RateLimitError:
        return "Sorry, I cannot access my AI service right now."

def speak(text):
    voice.Speak(text)

def listen():
    with sr.Microphone() as source:
        print("Listening..")
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        audio=recognizer.listen(source, phrase_time_limit=8)
    try:
        text=recognizer.recognize_google(audio)
        print("You said:",text)
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Speech service unavailable.")
        return ""

def handle_command(command):

    if command == "":
        return True
    
    elif "luna" in command:
        speak("Hello! How can I help you?")

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False
    
    elif "open google" in command:
        webbrowser.open("https://www.google.com/")

    elif "open facebook" in command:
        webbrowser.open("https://www.facebook.com/")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com/")

    elif "open linkedin" in command:
        webbrowser.open("https://linkedin.com")

    elif "current time" in command or "current date" in command or "todays date " in command or "time right now" in command:

        current_time=datetime.datetime.now()
        speak("current date and time is "+str(current_time))
        print(current_time)

    elif "hours ago" in command:

        duration=None
        for word in command.split():
           
           if word.isdigit():
               
               duration=int(word)

        previous_time=datetime.datetime.now()-datetime.timedelta(hours=duration)
        speak("its "+str(previous_time))
        print(previous_time)

    elif "minutes ago" in command:

        duration=None

        for word in command.split():
            if word.isdigit():
                duration=int(word)

        previous_time=datetime.datetime.now()-datetime.timedelta(minutes=duration)
        speak("its "+str(previous_time))
        print(previous_time)

    elif command.startswith("play"):

        song_name=command.replace("play ","").strip()

        if song_name in music.musicfile:
           pygame.mixer.music.load(music.musicfile[song_name])
           pygame.mixer.music.play()
        else:
             speak("i dont have that song")
             
    elif "pause the music" in command:
      pygame.mixer.music.pause()
      speak("Music paused.")

    elif "resume the music" in command:
      pygame.mixer.music.unpause()
      speak("Music resumed.")

    elif "stop the music" in command:
      pygame.mixer.music.stop()
      speak("Music stopped.")

    else:
        output=aiprocess(command)
        speak(output)
    return True

speak("Hey, initializing your voice assistant")

running=True
while running:
    command=listen()
    running=handle_command(command)