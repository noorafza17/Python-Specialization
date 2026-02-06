from tkinter import *
#creating app window
window=Tk()
window.geometry("500x500")#defining width nad height
window.config(background="pink")#backgorunf colour
window.title("Welcome to Fruit Shopping App")#title of window
fruitprice=0


label1=Label(window,text="Shopping App",font=("arial",30))
label1.place(x=180,y=20)
label2=Label(window,text="Select Fruit")
label2.place(x=170,y=100)

label3=Label(window,text="Quantity")
label3.place(x=160,y=140)


spinbox1=Spinbox(window,values=("Apple","Bananas","Mangoes","Watermelons"))
spinbox1.place(x=270,y=100)

spinbox2=Spinbox(window,values=(1,2,3,4,5,6,7,8,9,10))
spinbox2.place(x=260,y=140)

button1=Button(window,text="close",background="white",command=window.destroy)
button1.place(x=0,y=0)

def display():
    
    selectfruit=str(spinbox1.get()) #get is to get what you put in the entry box
    quantity=int(spinbox2.get())
    
    if (selectfruit=="Apple"):
        fruitprice=100
    elif (selectfruit=="Bananas"):
        fruitprice=50
    elif (selectfruit=="Mangoes"):
        fruitprice=200
    elif (selectfruit=="Watermelons"):
        fruitprice=180

    totalcost=fruitprice*quantity

    price="Your total cost is "+str(totalcost) 
    textbox.insert(END,price)

    price2="interpretation"+str(fruitprice)
    
textbox=Text(window,height=3)
textbox.place(x=100,y=200)


button2=Button(window,text="Total Cost",background="yellow",command=display)
button2.place(x=30,y=200)































window.mainloop()

#copy oaste new file
#diferent prices for fruits