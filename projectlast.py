from tkinter import *

window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="black")#backgorunf colour
window.title("Rock,Paper and Scissors")#title of window
firstplayerprice=10
secondplayerprice=10
score=0

label1=Label(window,text="Rock,Paper,Scissors",font=("arial",30))
label1.place(x=180,y=20)
label2=Label(window,text="First Player")
label2.place(x=170,y=100)
label3=Label(window,text="Second Player")
label3.place(x=160,y=140)

spinbox1=Spinbox(window,values=("Rock","Paper","Scissors"))
spinbox1.place(x=270,y=100)

spinbox2=Spinbox(window,values=("Rock","Paper","Scissors"))
spinbox2.place(x=260,y=140)

button1=Button(window,text="close",background="white",command=window.destroy)
button1.place(x=0,y=0)

def display():
    global firstplayerprice,secondplayerprice,score
    firstplayer=str(spinbox1.get()) #get is to get what you put in the entry box
    secondplayer=str(spinbox2.get())

    if (firstplayer=="Rock") and (secondplayer=="Rock"):
        firstplayerprice=secondplayerprice
    elif (firstplayer=="Scissors") and (secondplayer=="Scissors"):
        return
    elif (firstplayer=="Paper") and (secondplayer=="Paper"):
        return
    
    if (firstplayer=="Rock") and (secondplayer=="Paper"):
        firstplayerprice=0
        secondplayerprice=secondplayerprice+10
    elif (firstplayer=="Rock") and (secondplayer=="Scissors"):
        firstplayerprice=firstplayerprice+10
        secondplayerprice=secondplayerprice
    
    if (firstplayer=="Paper") and (secondplayer=="Rock"):
        firstplayerprice=firstplayerprice+10
        secondplayerprice=0
    elif (firstplayer=="Paper") and (secondplayer=="Scissors"):
        firstplayerprice=firstplayerprice
        secondplayerprice=secondplayerprice+10

    if (firstplayer=="Scissors") and (secondplayer=="Rock"):
        firstplayerprice=firstplayerprice
        secondplayerprice=secondplayerprice+10
    elif (firstplayer=="Scissors") and (secondplayer=="Paper"):
        firstplayerprice=firstplayerprice+10
        secondplayerprice=0
    
    if (firstplayerprice>secondplayerprice):
        score="First player won by ",firstplayerprice
    else:
        score="Second player won by ",secondplayerprice


    textbox.insert(END,score)

textbox=Text(window,height=3)
textbox.place(x=100,y=200)

button2=Button(window,text="Results",background="yellow",command=display)
button2.place(x=30,y=200)
















window.mainloop()