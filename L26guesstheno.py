import random
computerno=random.randint(1,31)
guess=0

while computerno!=guess:
    guess=int(input("guess a number?"))
    if computerno!=guess:
        print("Try Again")
else:
    print("Congratulations")