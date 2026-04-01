# Main.py 
# Originally created by Brandon Vandergriff
# Ruined by: Elliot Stewart

def funcStewart():
    print("what is your favorite number 1 - 5")
    coolness_number = int(input("Pick a number from 1 to 5: "))

    if coolness_number == 1:
        print("1 is a basic number and not very cool")
    elif coolness_number == 2:
        print("2 is a very cool number its nice in math and is my favorite")
    elif coolness_number == 3:
        print("3 is not a coll number and is ugly!")
    elif coolness_number == 4:
        print("4 is a cool number and it looks nice.")
    elif coolness_number == 5:
        print("5 you picked it because it is a big number but big numbers are cool!")
    else:
        print("Invalid choice. Pick a number between 1 and 5.")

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
    print(r"""
               __n__n__
        .------`-\00/-'
      /  ##  ## (oo)
      / \## __   ./
        |//YY \|/
        |||   |||
    """)

if __name__ == "__main__":
    funcStewart()
    funcVandergriff()
    fightClub()