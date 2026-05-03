import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import time
import os



r = sr.Recognizer()
engine = pyttsx3.init()
min = pyttsx3.init()


while True:
    r = sr.Recognizer()
    engine.setProperty("rate",150)
    min.setProperty("rate",150)

    with sr.Microphone() as source:
        print("listen...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio, language="en-US").lower()
        print("you said:", text)
        if "mini" in text or "mimi" in text:
            engine.say("Yes, I'm Mini. Can you hear me? What do you want help with?")
            engine.runAndWait()
        elif "open youtube" in text:
            url1 = "https://www.youtube.com/@MrLololoshka/videos"
            os.system(f'start chrome "{url1}"')
        elif "disc" in text:
            webbrowser.open("discord://")
        elif "war" in text or "code" in text:
            url2 = "https://www.codewars.com/dashboard"
            os.system(f'start chrome "{url2}"')
        elif "stop" in text:
            break
        else:
            engine.say("HA")
            engine.runAndWait()



    except Exception as e:
        print("Error:", e)
    

