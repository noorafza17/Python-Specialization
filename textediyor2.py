from tkinter import *
from tkinter.filedialog import *
window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="pink")#backgorunf colour
window.title("Text Creat and View")#title of window


def openfile():
    filepath=askopenfile(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])#telling python which file type opens
    listbox1.delete(0,END)#deletes the thing before opening new file
    items=filepath.readlines()
    for i in items:
        listbox1.insert(END,i)

def saveas():
    filename= asksaveasfile(defaultextension=".txt")
    for i in listbox1.get(0,END):
        print(i,file=filename)
        listbox1.delete(0,END)
    

label1=Label(window,text="Text Editor",font=("times new roman",40))
label1.place(x=150,y=20)

button1=Button(window,text="open file",background="white",width=20,command=openfile)
button1.place(x=50,y=100)

button2=Button(window,text="save as",background="white",width=20,command=saveas)
button2.place(x=50,y=140)


listbox1=Listbox(window,width=80,height=40)
listbox1.place(x=50,y=180)






























window.mainloop()
