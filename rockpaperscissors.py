from tkinter import *
import random

window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="black")#backgorunf colour
window.title("Rock,Paper and Scissors")#title of window

compscore=0
playerscore=0
rock=1
paper=2
scissors=3
score=0

label1=Label(window,text="Rock,Paper,Scissors",font=("arial",30))
label1.place(x=180,y=20)
label2=Label(window,text="guess")
label2.place(x=170,y=100)

entry2=Entry(window,width=30)
entry2.place(x=270,y=100)

button1=Button(window,text="close",background="white",command=window.destroy)
button1.place(x=0,y=0)

def display():
    global playerscore,compscore,score
    guess = int(entry2.get())
    computerno=random.randint(1,3)


    if (guess==1) and (computerno==1):
        compscore=playerscore
    elif (guess==2) and (computerno==2):
        return
    elif (guess==3) and (computerno==3):
        return 
        
    if (guess==1) and (computerno==2):
        compscore=compscore+10
        playerscore=playerscore
    elif (guess==1) and (computerno==3):
        compscore=compscore
        playerscore=playerscore+10

    if (guess==2) and (computerno==1):
        compscore=compscore
        playerscore=playerscore+10
    elif (guess==2) and (computerno==3):
        playerscore=playerscore
        compscore=compscore+10
        
    if (guess==3) and (computerno==1):
        playerscore=playerscore
        compscore=compscore+10
    elif (guess==3) and (computerno==2):
        playerscore=playerscore+10
        compscore=compscore

    if (playerscore>compscore):
        score="player won by ",playerscore
    else:
        score="Computer won by ",compscore
        
    textbox.insert(END,score)

def new_func():
    return

textbox=Text(window,height=3)
textbox.place(x=100,y=200)

button2=Button(window,text="Results",background="yellow",command=display)
button2.place(x=30,y=200)
        
        
        






















window.mainloop()