import speech_recognition as sr

while True:
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Скажи что-нибудь...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio, language="en-US")
        print("Ты сказал:", text)
    except Exception as e:
        print("Ошибка:", e)
    
    