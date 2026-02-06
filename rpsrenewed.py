from tkinter import *
import random

window = Tk()
window.geometry("500x500")
window.config(background="black")
window.title("Rock, Paper, Scissors")

compscore = 0
playerscore = 0

label1 = Label(window, text="Rock, Paper, Scissors", font=("arial", 20), bg="black", fg="white")
label1.place(x=120, y=20)

label2 = Label(window, text="Enter 1=Rock, 2=Paper, 3=Scissors", bg="black", fg="white")
label2.place(x=120, y=70)

entry2 = Entry(window, width=10)
entry2.place(x=200, y=100)

button1 = Button(window, text="Close", background="white", command=window.destroy)
button1.place(x=0, y=0)

textbox = Text(window, height=5, width=40)
textbox.place(x=100, y=200)

def display():
    global playerscore, compscore
    guess = entry2.get().strip()
    if not guess.isdigit():
        textbox.delete("1.0", END)
        textbox.insert(END, "Please enter 1, 2 or 3 only!\n")
        return
   
    guess = int(guess)
    if guess not in [1, 2, 3]:
        textbox.delete("1.0", END)
        textbox.insert(END, "Invalid choice. Enter 1=Rock, 2=Paper, 3=Scissors\n")
        return

    computerno = random.randint(1, 3)

    # Rock = 1, Paper = 2, Scissors = 3
    if guess == computerno:
        result = "It's a draw!"
    elif (guess == 1 and computerno == 3) or \
         (guess == 2 and computerno == 1) or \
         (guess == 3 and computerno == 2):
        playerscore += 10
        result = "Player wins this round!"
    else:
        compscore += 10
        result = "Computer wins this round!"

    # Display results
    textbox.delete("1.0", END)
    textbox.insert(END, f"Player Score: {playerscore}\n")
    textbox.insert(END, f"Computer Score: {compscore}\n")
    textbox.insert(END, f"Computer chose: {computerno}\n")
    textbox.insert(END, result)

button2 = Button(window, text="Play", background="yellow", command=display)
button2.place(x=200, y=150)

window.mainloop()