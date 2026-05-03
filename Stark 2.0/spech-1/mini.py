import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import time

# Инициализация
r = sr.Recognizer()


# Функция для озвучивания
def speak(text):
    pyt = pyttsx3.init()
    pyt.stop()
    pyt.say(text)
    pyt.runAndWait()
    time.sleep(1)

# Главная функция ассистента
def mini():
    pyt = pyttsx3.init()
    pyt.setProperty("rate",150)
    speak("Hello, I'm Mini.")

    while True:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source)

        try:
            text1 = r.recognize_google(audio, language="en-US").lower().strip()
            print("You said:", text1)

            if "mini time" in text1:
                now = datetime.datetime.now().strftime("%H:%M")
                print(now)
                speak("Current time is " + now)
                

            elif "open youtube" in text1:
                url1 = "https://www.youtube.com/"
                webbrowser.open(url1)
                speak("YouTube opened")
                time.sleep(0.3)

            elif "stop" in text1:
                speak("Shut Down")
                break

            else:
                speak("I heard " + text1)

        except Exception as er:
            print("Error:", er)

# Запуск ассистента
mini()



