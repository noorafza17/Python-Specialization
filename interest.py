from tkinter import *

# creating app window
window = Tk()
window.geometry("500x500")  # defining width and height
window.config(background="blue")  # background colour
window.title("Simple Interest Calculator")  # title of window

label1 = Label(window, text="Simple Interest Calculator", font=("arial", 20), bg="pink")
label1.place(x=120, y=20)

label2 = Label(window, text="Enter the principal amount", bg="pink")
label2.place(x=150, y=100)

label3 = Label(window, text="Select rate", bg="pink")
label3.place(x=150, y=140)

label4 = Label(window, text="Select time in years", bg="pink")
label4.place(x=150, y=180)

spinbox2 = Spinbox(window, from_=4, to=20)  # 100 rupee notes
spinbox2.place(x=270, y=140)

spinbox3 = Spinbox(window, from_=1, to=20)  # 50 rupee notes
spinbox3.place(x=270, y=180)

entry1=Entry(window,width=30)
entry1.place(x=320,y=100)

def display():
    # get quantities
    principal= int(entry1.get())
    rate= int(spinbox2.get())
    time= int(spinbox3.get())

    total =(principal)*(rate)*(time)/100

    textbox.delete("1.0", END)  # clear previous result
    textbox.insert(END, "Your total simple interest is is ₹{total}") #f=format. 

textbox = Text(window, height=3, width=40)
textbox.place(x=100, y=250)

button2 = Button(window, text="Total Cost", background="yellow", command=display)
button2.place(x=30, y=220)

button1 = Button(window, text="Close", background="white", command=window.destroy)
button1.place(x=0, y=0)






























window.mainloop()
