print("-----------------------------------Quiz--------------------------------------")
print("                    Your goal is to score 20 points")

total_score=0
def question():
    print("--------------------------Questions about football---------------------------")


    print("You will receive 3 points for answering this question correctly")
    print("          Who has the most official goals?")
    print("     A)Messi    B)Maradona   C)Pele   D)C.Ronaldo")
    q=input("Your Answer:")
    if q=="D":
        print("That's right.")
        total_score=+3
    else:
        print("Wrong")
        total_score=+0



    print("You will receive 3 points for answering this question correctly")
    print(               "Who has the most trophies?")
    print("         A)C.Ronaldo   B)Pele   C)Messi   D)Zidane")
    q1=input("Your Answer:")
    if q1=="C":
        print("That's right.")
        total_score=total_score+3
    else:
        total_score=total_score+0
        print("Wrong")

    print("You will receive 4 points for answering this question correctly")
    print("       How many teams has Sergio Ramos been on?")
    print("             A)4   B)3   C)5   D)6")
    q2=input("Your Answer:")
    if q2=="A":
        print("That's right.")
        total_score=total_score+4
    else:
        total_score=total_score+0
        print("Wrong")



    print("--------------------------Questions About Car Brands---------------------------")
    print(       "You will receive 5 points for answering this question correctly")
    print("                   Which car was first introduced?")
    print("    A)Benz Patent-Motorwagen   B)Bayerische Motoren Werke AG C)Mercedes   D)Toyota")
    q3=input("Your Answer:")
    if q3=="A":
        print("That's right.")
        total_score=total_score+5
    else:
        total_score=total_score+0
        print("Wrong")
    print(       "You will receive 3 points for answering this question correctly")
    print("                    The car that sells the most?")
    print("                A)Bmw    B)Ford  C)Mercedes   D)Toyota")
    q4=input("Your Answer:")
    if q4=="D":
        print("That's right.")
        total_score=total_score+3
    else:
        total_score=total_score+0
        print("Wrong")
    print(       "You will receive 2 points for answering this question correctly")
    print("            Which car brand was originally a military vehicle?")
    print("                A)Bmw    B)Ford  C)Jeep  D)Mercedes")
    q5=input("Your Answer:")
    if q5=="A" or q5=="C":
        print("That's right.")
        total_score=total_score+2
    else:
        total_score=total_score+0 
        print("Wrong")
    print(total_score,"/20")
    if total_score==20:
        print("Successfully passed this question ")
    elif total_score<=15 and total_score>10:
        print("You could have done better")
    elif total_score==0 or total_score<10:
        print("You failed")

        
    
    



question()

































































































