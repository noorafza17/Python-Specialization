import random

compscore=0
playerscore=0
rock=1
paper=2
scissors=3

for i in range(1,11):
    computerno=random.randint(1,3)
    guess=int(input("1-rock,2-paper,3-scissors"))
    if computerno==1:
        if guess==1:
            print("draw,you both selected rock")
        elif guess==2:
            print("You won,computer selected rock and you selected paper.")
            playerscore=playerscore+1
            print("You have scored", playerscore)
        elif guess==3:
            print("You lost,since computer selected rock.")
            compscore=compscore+1
            print("Computer scored",compscore)
    
    if computerno==2:
        if guess==1:
            print("you lost,computer selected paper")
            compscore=compscore+1
            print("Computer scored",compscore)
        elif guess==2:
            print("draw,you both selected paper.")
        elif guess==3:
            print("You won,since computer selected paper.")
            playerscore=playerscore+1
            print("You scored",playerscore)

    if computerno==3:
        if guess==1:
            print("you won,computer selected scissors")
            playerscore=playerscore+1
            print("You scored",playerscore)
        elif guess==2:
            print("you lost,computer selected scissors.")
            compscore=compscore+1
            print("Computer scored",compscore)
        elif guess==3:
            print("draw,since you both selected scissors.")
if compscore>playerscore:
    print("Computer has scored",compscore)
    print("You have scored",playerscore)
    print("Computer Won")
else:
    print("Computer has scored",compscore)
    print("You have scored",playerscore)
    print("You won")