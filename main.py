# Main.py
# Originally created by Brandon Vandergriff
# Ruined by: Wesley Ni
# Ruined by: Fenil Patel
# Ruined by: Ethan Gentry
# Ruined by: Cristian Rocha
# Ruined by: Ivette Garcia
# Ruined by: Brandon Soto
# Ruined by: Vincent Pestilli

import random


def funcRocha():
    quotes = [
        "If strength is your virtue, then what are you without it?",
        "You seek answers, but have you yet questioned the question?",
        "If knowledge is power, why do the wise feel so powerless?",
        "You ask me for guidance, but can a man be guided who does not know he is lost?",
        "If certainty is your comfort, what will you do when doubt arrives?",
        "The unexamined life is not worth living — so why do you avoid the mirror?",
        "If love is your anchor, what happens when the sea dries up?",
        "You think you know, but do you know that you know nothing?",
        "If time is your enemy, why do you waste it asking a program for wisdom?",
        "True wisdom begins when you realize this 8-Ball knows more than you.",
    ]
    print("The Socratic 8-Ball has spoken:")
    print(f'  "{random.choice(quotes)}"')


import random

def funcVandergriff():
    print("")


def funcGarcia():
    number = int(input("Want to hear a joke? Enter 1 for yes and 2 for no: "))

    if number == 1:
        print("Joke failed to load")
      
    elif number == 2:
        print("You're mean")
      
    else:
        print("You don't deserve to hear a joke if you can't even type 1 or 2")
    

def funcWells():
    for i in range(4):
        print("Crazy? I was crazy once. They locked me in a room. A rubber room. A rubber room with rats. And rats make me crazy.")


def funcNi():
  print(r"""
 _____
< Cow >
 -----
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
  """)


def funcPatel():
    print("Tigers are awesome.")


def funcGentry():
    print("Check out this awesome fish: ")
    print("><(((*>")
    print("Isn't he awesome?")

#May require you to pip install pyjokes
import pyjokes

def funcPestilli():
    jokesNum = int(input("How many jokes would you like? \n> "))
    while (jokesNum > 0):
      print(pyjokes.get_joke())
      jokesNum -= 1


def funcSoto():
    names = ["Ironclad", "Silent", "Regeant", "Necrobinder", "Defect"]
    number = random.randint(1, 5)

    print(f"Choose This Character: {names[number -1]}")


def funcIsmail():

    # horse
    # r means raw string btw
    print(r"Hey, I am Ismail")


def fightClub(): 
    print("1.First rule of fight club do not talk about club")
    print("His name is Robert Polson. ")

if __name__ == "__main__":
    funcVandergriff()
    funcPatel()
    funcRocha()
    funcPestilli()
    fightClub()
    funcGentry()
    funcGarcia()
    funcSoto()
    funcIsmail()
    fightClub()
