import random


# def Guess_number(a,b):
#     while a !=b:
#         b = int(input("Enter Number:"))
#         if a == b:
#             print( "You Win")
#         elif a>b:
#             print("To hight")
#         elif a<b:
#             print("To low")

    
    
# a = random.randint(1,30)
# b = int(input("Enter Number:"))
# print(Guess_number(a,b))

def mass(mass):
        moon = 6.03
        mars = 2.66
        venera = 1.10
        jupiter = 0.42
        mercury = 2.64
        print("|    |   ")
        print("|Nasa--------------------------------------")
        print("|    |   ")
        print("You can see your mass on other planets.")
        print("Menu: Moon--Mars--Venera--Jupiter--Mercury")
        planet = input("Enter planet:")
        if planet.lower() == "moon":
                return f" Your Mass on the Moon---{round((int(mass) / moon),2)}"
        elif planet.lower() == "mars":
                return f" Your Mass on the Moon---{round((int(mass) / mars),2)}"
        elif planet.lower() == "venera":
                return f" Your Mass on the Moon---{round((int(mass) / venera),2)}"
        elif planet.lower() == "jupiter":
                return f" Your Mass on the Moon---{round((int(mass) / jupiter),2)}"
        elif planet.lower() == "mercury":
                return f" Your Mass on the Moon---{round((int(mass) / mercury),2)}"
mass1 = input("Enter Your Mass:")
print(mass(mass1))