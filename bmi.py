from tkinter import *
#creating app window
window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="light blue")#backgorunf colour
window.title("BMI Calculator")#title of window

label1=Label(window,text="BMI Calculator",font=("arial",30))
label1.place(x=180,y=20)
label2=Label(window,text="weight")
label2.place(x=170,y=100)


entry1=Entry(window,width=30) 
entry1.place(x=230,y=100)


label3=Label(window,text="height")
label3.place(x=170,y=130)

entry2=Entry(window,width=30)
entry2.place(x=230,y=130)

button1=Button(window,text="close",background="white",command=window.destroy)
button1.place(x=0,y=0)

def display():
    weight=float(entry1.get()) #get is to get what you put in the entry box
    height=float(entry2.get())
    bmi=weight / ((height / 100) ** 2)
    if (bmi<18.5):
        answer="You are underweight"
    if (bmi>18.5) and (bmi<24.9):
        answer="You are healthy"  
    elif (bmi>25):
        answer="You are overweight"
    elif (bmi>30):
        answer="You are suffering from Obesity"
    message="Your BMI is"+str(bmi)
    textbox.insert(END,message)
    message2="interpretation"+str(answer)
    textbox2.insert(END,answer)

    
   
textbox=Text(window,height=3)
textbox.place(x=50,y=200)
button2=Button(window,text="result",background="pink",command=display)
button2.place(x=50,y=50)



textbox2=Text(window,height=3)
textbox2.place(x=50,y=280)



window.mainloop()




###shopping app: label1 ask what with optionx
#label2 ask how muhc
#labe; 3total score

