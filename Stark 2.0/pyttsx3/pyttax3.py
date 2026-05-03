import pyttsx3
engine = pyttsx3.init()          # დასაწყისში ეს უნდა მივუთითოთ    
engine.setProperty("rate",150)   # შეგვიძლია მივუთითოთ სიჩქარე

engine.setProperty("volume",1)   # ვუთითებთ  როგორ ხმამაღლა იტყვის


engine.say("hello")       # say ვწერთ რაც გვინდა რომ თქვას




engine.runAndWait()                  # ამას გამოაქვს ხმა




