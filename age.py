from tkinter import *
#creating app window
window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="pink")#backgorunf colour
window.title("Age Calculator App")#title of window
age=0

label1=Label(window,text="Age Calculator",font=("arial",30))
label1.place(x=180,y=20)

label2=Label(window,text="Enter current year")
label2.place(x=90,y=100)

entry1=Entry(window,width=30) 
entry1.place(x=230,y=100)

label2=Label(window,text="Enter your Date of Birth")
label2.place(x=90,y=130)

entry2=Entry(window,width=30) 
entry2.place(x=230,y=130)

def display():
    entercurrentyear=int(entry1.get()) #get is to get what you put in the entry box
    enteryourdateofbirth=int(entry2.get())

    age=entercurrentyear-enteryourdateofbirth
    message="Your age is "+str(age)
    textbox.insert(END,message)

textbox=Text(window,height=3)
textbox.place(x=100,y=200)

button1=Button(window,text="Result",background="yellow",command=display)
button1.place(x=50,y=200)

button2=Button(window,text="close",background="red",command=window.destroy)
button2.place(x=0,y=0)








window.mainloop()