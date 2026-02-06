from tkinter import *
from tkinter.ttk import Combobox
#creating app window
window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="pink")#backgorunf colour
window.title("Table App")#title of window
number=IntVar()

def multiplication():
    table=""
    for i in range(1,11):
        table=table+str(number.get()*i)+"\n" #backslash n
    result.configure(text=table)


label1=Label(window,text="Table App",font=("times new roman",40))
label1.place(x=150,y=20)

button1=Button(window,text="Generate",background="white",width=20,command=multiplication)
button1.place(x=50,y=100)

dropdown = Combobox(window, textvariable = number)

dropdown["values"] = list(range(1, 101))

dropdown.place(x=195, y = 80)

result=Label(window)
result.place(x=100,y=150)

window.mainloop()