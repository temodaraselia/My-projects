import datetime 
import webbrowser
import random

print("██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")
print("---------------------------------------------------Hello, I'm Jarvis. How can I help you?-------------------------------------------------------------------------")
print("██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")
print("-------------------------------------------------------------------Menu-------------------------------------------------------------------------------------------")
print("██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")
print("--1)time -- 2)open-youtube -- 3) open-facebook -- 4)Calculator -- 5) Create_Bio -- 6)Game - Guess - Random - Number--7) open-discord--8)Game rps-----------------")
print("------------------------------------------------------------9) Mass----------------------------------------------------------------------------------------------")
print("██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")

def jarvis (Command):

    if Command == "1":
        def time():
            time_now = datetime.datetime.now()
            print(f"Time Now {time_now}")
            
        time()

    elif Command == "2":
        def open_youtube():
            url1 = "https://www.youtube.com/@Goal_Oriented_Academy__GOA"
            webbrowser.open(url1)
        open_youtube()

    elif Command == "3":
        def open_facebook():
            url2 = "https://www.facebook.com/"
            webbrowser.open(url2)
        open_facebook()

    elif Command == "4":
        def calculator(a,o,b):
            if o == "1" :
                return f"{a} + {b} = {a + b}  "
            elif o == "2":
                return f"{a} - {b} = {a - b}  "
            elif o == "3":
                return f"{a} * {b} = {a * b}  "
            else:
                return f"{a} / {b} = {a / b}  "
        a = int(input("Enter Number:"))
        print("Chose operator: 1) +  -- 2) - -- 3) * -- 4) /")
        o = input(":")
        b = int(input("Enter Number:"))
        print(calculator(a,o,b))

    elif Command == "5":
        def bio(name,lastname,age,hobbi,):
            print("███████Biographi███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")
            print(f"მე მქვია {name ,lastname}. ვარ {age} წლის და ვცხოვრობ ცხოვრების იმ ეტაპზე, სადაც ყოველი დღე ახალი შესაძლებლობაა საკუთარი თავის უკეთესად გაცნობისთვის")
            print("და განვითარებისთვის.ბუნებით ვარ მიზანდასახული, პასუხისმგებლიანი და ყოველთვის ვცდილობ, რომ ჩემს გარშემო პოზიტიური გარემო შევქმნა. მჯერა, რომ წარმატების მთავარი")
            print("გასაღები შრომა, მონდომება და საკუთარი თავის რწმენაა.")
            print("███████Hobbi█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")
            print(f"ჩემი ჰობი არის {hobbi}. ეს საქმიანობა მაძლევს ენერგიას, შთაგონებას და მეხმარება, გამოვხატო ჩემი შინაგანი სამყარო. თავისუფალ დროს სიამოვნებით ვუთმობ დროს იმას,")
            print("რაც მაბედნიერებს და მაძლიერებს.მომავალში მსურს გავიზარდო როგორც პიროვნულად, ასევე პროფესიულად და ჩემი შესაძლებლობები მაქსიმალურად გამოვიყენო, რათა დავტოვო ჩემი კვალი სამყაროში.")
            print("██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████")
        name = input("Enter Your Name:")
        lastname = input("Enter Your LastName:")
        age = int(input("Enter Your Age:"))
        hobbi = input("Enter Your Hobbi:")
        bio(name,lastname,age,hobbi)
    elif Command == "6":
        def Guess_number(a,b):
            while a !=b:
                b = int(input("Enter Number:"))
                if a == b:
                    print( "You Win")
                elif a>b:
                    print("To hight")
                elif a<b:
                    print("To low")

        a = random.randint(1,30)
        b = int(input("Enter Number:"))
        Guess_number(a,b)



    elif Command == "7":
        def open_discord():
            webbrowser.open("discord://")
        open_discord()
    
    elif Command == "8":
        print("Rock--Paper,Scissors")
        def rps(j,p):
            if p == j:
                return "Draw!"
            elif p == 'rock' and j == 'scissors':
                return "Player 1 won!"
            elif p == 'scissors' and j == 'paper':
                return "Player 1 won!"
            elif p == 'paper' and j == 'rock':
                return "Player 1 won!"
            else:
                return "Jarvis won!"
        a = "rock"
        b = "paper"
        c = "scissors"
        j = random.choice([a,b,c])
        p = input("Enter:").lower()
        print("jarvis--"+j,"--"+"player--"+p)
        print(rps(j,p))

    elif Command == "9":
        def mass(mass):
            moon = 6.03
            mars = 2.66
            venus = 1.10
            jupiter = 0.42
            mercury = 2.64
            print("|    | |    | |    | |    | |    | |    | |")
            print("|Nasa--------------------------------------")
            print("|    | |    | |    | |    | |    | |    | |")
            print("You can see your mass on other planets.")
            print("Menu: Moon--Mars--Venus--Jupiter--Mercury")
            planet = input("Enter planet:")
            if planet.lower() == "moon":
                return f" Your Mass on the Moon---{round((int(mass) / moon),2)}"
            elif planet.lower() == "mars":
                return f" Your Mass on the Mars---{round((int(mass) / mars),2)}"
            elif planet.lower() == "venus":
                return f" Your Mass on the Venus---{round((int(mass) / venus),2)}"
            elif planet.lower() == "jupiter":
                return f" Your Mass on the Jupiter---{round((int(mass) / jupiter),2)}"
            elif planet.lower() == "mercury":
                return f" Your Mass on the Mercury---{round((int(mass) / mercury),2)}"
        mass1 = input("Enter Your Mass:")
        print(mass(mass1))


    else:
        print("Command Error")
    

    while True:
        Command = input("Enter Command or / Exit:")
        if Command.lower() == "exit":
            print("bye")
            break
        jarvis(Command)            


  
Command = input("Enter Command:")
jarvis(Command)