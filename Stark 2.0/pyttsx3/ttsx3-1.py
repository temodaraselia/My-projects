# import pyttsx3

# v = pyttsx3.init()
# v.setProperty("rate",150                              არ მუშაობს

# v.say("How are you")
# v.runAndWait()
# H = input("How are you:").lower()

# if H == "good":
#     v.say("hello")
    
   
    
# elif H == "bad":
#     v.say("Dont worry, We can fix it")

# v.runAndWait()

import pyttsx3

# функция для озвучки текста
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    engine.say(text)
    engine.runAndWait()

# говорим первую фразу
speak("How are you?")

# ждём ввод пользователя
H = input("How are you: ").lower()

# отвечаем после ввода
if H == "good":
    speak("Perfect, continue the same thing")
elif H == "bad":
    speak("Don't worry, we can fix it")
else:
    speak("I see, thanks for telling me")