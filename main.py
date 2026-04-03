# Main.py 
# Originally created by Brandon Vandergriff
# Ruined by: Vincent Pestilli

#May require you to pip install pyjokes
import pyjokes

def funcPestilli():
    jokesNum = int(input("How many jokes would you like? \n> "))
    while (jokesNum > 0):
      print(pyjokes.get_joke())
      jokesNum -= 1


def fightClub(): 
    print("\n\nGuys, we're not supposed to talk about this. ")
    numFights = int(input("Give me a number: "))
    while (numFights > 0):
      print("Fight!")
      numFights -= 1

if __name__ == "__main__":
    funcPestilli()
    fightClub()