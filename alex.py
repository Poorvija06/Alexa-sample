import sounddevice as sd
import numpy as np
import speech_recognition as sr
from gtts import gTTS
import pygame
import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys
import os

listener = sr.Recognizer()

def engine_talk(text):
    print(f"Alexa is saying: {text}")
    tts = gTTS(text=text, lang='en')
    filename = "voice.mp3"
    tts.save(filename)

    # Play audio using pygame
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        continue

    # Stop and unload before deleting
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    os.remove(filename)


def record_audio(duration=5, samplerate=16000):
    print("Listening...")
    audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()
    return np.squeeze(audio_data)

def user_commands():
    try:
        audio_array = record_audio()
        audio_data = sr.AudioData(audio_array.tobytes(), 16000, 2)
        command = listener.recognize_google(audio_data)
        command = command.lower()
        if 'alexa' in command:
            command = command.replace('alexa', '')
            print(f"User said: {command}")
            return command
    except Exception as e:
        print(f"Error: {e}")
        return ""
    
def run_alexa():
    command = user_commands()
    if command:
        if 'play' in command:
            song = command.replace('play', '')
            engine_talk('Playing ' + song)
            pywhatkit.playonyt(song)
        elif 'time' in command:
            time = datetime.datetime.now().strftime('%I:%M %p')
            engine_talk('The current time is ' + time)
        elif 'who is' in command:
            name = command.replace('who is', '')
            info = wikipedia.summary(name, 1)
            print(info)
            engine_talk(info)
        elif 'joke' in command:
            engine_talk(pyjokes.get_joke())
        elif 'stop' in command:
            sys.exit()
        else:
            engine_talk('I could not hear you properly')
    else:
        engine_talk('I did not catch that. Please speak again.')

while True:
    run_alexa()
