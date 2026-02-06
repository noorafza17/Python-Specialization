from tkinter import *

# creating app window
window = Tk()
window.geometry("500x500")  # defining width and height
window.config(background="pink")  # background colour
window.title("Denomination Calculator")  # title of window

label1 = Label(window, text="Denomination Calculator", font=("arial", 20), bg="pink")
label1.place(x=120, y=20)

label2 = Label(window, text="Select 500 rupee notes", bg="pink")
label2.place(x=170, y=100)

label3 = Label(window, text="Select 100 rupee notes", bg="pink")
label3.place(x=170, y=140)

label4 = Label(window, text="Select 50 rupee notes", bg="pink")
label4.place(x=170, y=180)

# spinboxes for user input
spinbox1 = Spinbox(window, from_=0, to=20)  # 500 rupee notes
spinbox1.place(x=320, y=100)

spinbox2 = Spinbox(window, from_=0, to=20)  # 100 rupee notes
spinbox2.place(x=320, y=140)

spinbox3 = Spinbox(window, from_=0, to=20)  # 50 rupee notes
spinbox3.place(x=320, y=180)

button1 = Button(window, text="Close", background="white", command=window.destroy)
button1.place(x=0, y=0)

def display():
    # get quantities
    qty500 = int(spinbox1.get())
    qty100 = int(spinbox2.get())
    qty50 = int(spinbox3.get())

    # calculate total
    total = (500 * qty500) + (100 * qty100) + (50 * qty50)

    # show result
    textbox.delete("1.0", END)  # clear previous result
    textbox.insert(END, f"Your total cost is ₹{total}") #f=format. 

textbox = Text(window, height=3, width=40)
textbox.place(x=100, y=250)

button2 = Button(window, text="Total Cost", background="yellow", command=display)
button2.place(x=30, y=220)

window.mainloop()




























window.mainloop()