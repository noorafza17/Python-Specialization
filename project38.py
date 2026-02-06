from tkinter import *
#creating app window
window=Tk()
window.geometry("400x300")#defining width nad height
window.config(background="black")#backgorunf colour
window.title("Getting Started with Widgets")#title of window
answer=0

#heading
label1=Label(window,text="Calculator",font=("arial",30),background="orange")
label1.place(x=180,y=20)

label2=Label(window,text="Select the Operator")
label2.place(x=90,y=100)

spinbox1=Spinbox(window,values=("+","-","*","/"))
spinbox1.place(x=220,y=100)


label3=Label(window,text="Enter the first number")
label3.place(x=90,y=130)

entry2=Entry(window,width=30)
entry2.place(x=220,y=130)

label4=Label(window,text="Enter the second number")
label4.place(x=90,y=160)

entry3=Entry(window,width=30)
entry3.place(x=250,y=160)


button1=Button(window,text="close",background="red",command=window.destroy)
button1.place(x=0,y=0)
def display():
    selecttheoperator=(spinbox1.get())
    firstnumber=int(entry2.get()) #get is to get what you put in the entry box
    secondnumber=int(entry2.get())
    
    if (selecttheoperator=="+"):
        answer=firstnumber+secondnumber
    elif (selecttheoperator=="-"):
        answer=secondnumber-firstnumber
    elif (selecttheoperator=="*"):
        answer=firstnumber*secondnumber
    elif (selecttheoperator=="/"):
        answer=secondnumber/firstnumber
    
    message="Answer = "+str(answer)
    
    textbox.insert(END,message)
    
textbox=Text(window,height=3)
textbox.place(x=80,y=200)
button2=Button(window,text="result",background="pink",command=display)
button2.place(x=30,y=200)



window.mainloop()

#use spinbox