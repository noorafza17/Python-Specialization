#tkinder is a graphical library of pyhton that helps us create the app,wjere all functions start with Capital
from tkinter import *
#creating app window
window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="green")#backgorunf colour
window.title("My First Tkinter App")#title of window

#heading
label1=Label(window,text="First App",font=("arial",30))
label1.place(x=180,y=20)
label2=Label(window,text="name")
label2.place(x=170,y=100)


entry1=Entry(window,width=30)  ####3
entry1.place(x=230,y=100)

button1=Button(window,text="close",background="red",command=window.destroy)
button1.place(x=0,y=0)

label3=Label(window,text="age")
label3.place(x=170,y=120)

entry2=Entry(window,width=30)
entry2.place(x=230,y=120)

def display():
    name=entry1.get() #get is to get what you put in the entry box
    age=entry2.get()
    message="Good Morning "+name +age
    textbox.insert(END,message)
    
textbox=Text(window,height=3)
textbox.place(x=50,y=200)
button2=Button(window,text="greeting",background="blue",command=display)
button2.place(x=50,y=50)



window.mainloop()


###extra homework==== design window for bmi