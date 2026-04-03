# Main.py 
# Originally created by Brandon Vandergriff
# Ruined by: Brandon Soto
import random

def funcVandergriff():

    # horse
    # r means raw string btw
    print(r"""

                                       ._ o o
                                       \_`-)|_
                                    ,""       \ 
                                  ,"     |   ಠ ಠ. 
                                ,"      ,-\__    `.
                              ,"       /     `--._;)
                            ,"        /
                          ,"         /
                    """)

def fightClub(): 
    print("Guys, we're not supposed to talk about this. ")

def funcSoto():
    names = ["Ironclad", "Silent", "Regeant", "Necrobinder", "Defect"]
    number = random.randint(1, 5)

    print(f"Choose This Character: {names[number -1]}")

def fightClub():
    print("Guys choose this character to play during fight club, we're going to play some STS 2.")

if __name__ == "__main__":
    funcVandergriff()
    fightClub()
    funcSoto()
