import speech_recognition as sr

while True:
    r = sr.Recognizer()

    with sr.Microphone() as mic:
        print("say...")
        r.adjust_for_ambient_noise(mic,duration=1)
        audio = r.listen(mic)
    try:
        text = r.recognize_google(audio,language = "en-US")
        if text == "hello":
            print("Hello Stark!")
        elif text == "bye":
            print("Goodbye!")
        elif text == "stop":
            print("Shut Down")
            break
        else:
            print("I heard:",text)
    except Exception as e:
        print("Error:",e)


