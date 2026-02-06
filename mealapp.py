from tkinter import *

# creating app window
window = Tk()
window.geometry("500x500")  # defining width and height
window.config(background="blue")  # background colour
window.title("Meal Ordering App")  # title of window

label3 = Label(window, text="Meal Ordering App", font=("arial", 20), bg="pink")
label3.place(x=140, y=20)

label1 = Label(window, text="Enter email", bg="pink") #statement
label1.place(x=50, y=80)

entry1=Entry(window,width=30)
entry1.place(x=180, y=80)

label2 = Label(window, text="Enter password", bg="pink") #statement
label2.place(x=50, y=120)

entry2=Entry(window,width=30)
entry2.place(x=180, y=120)

label4 = Label(window, text="What food would you like, select your choice from the following options", bg="pink") #email
label4.place(x=50, y=170)

label5 = Label(window, text="What beverage would you like, select your choice from the following options", bg="pink") #password
label5.place(x=50, y=290)

label6 = Label(window, text="What desert would you like, select your choice from the following options", bg="pink") #statement
label6.place(x=50, y=410)

label7 = Label(window, text="Options", bg="pink") #statement
label7.place(x=50, y=210)

label8 = Label(window, text="Quantity", bg="pink") #statement
label8.place(x=280, y=210)

label9 = Label(window, text="Options", bg="pink") #statement
label9.place(x=50, y=330)

label10 = Label(window, text="Quantity", bg="pink") #statement
label10.place(x=280, y=330)

label11 = Label(window, text="Options", bg="pink") #statement
label11.place(x=50, y=450)

label12 = Label(window, text="Quantity", bg="pink") #statement
label12.place(x=280, y=450)


spinbox1=Spinbox(window,values=("Chicken Sandwich","Chicken Burger","Veg Sandwich","Veg Burger","Nuggets"),width=30)
spinbox1.place(x=50, y=240)

spinbox2=Spinbox(window,from_=1, to=10)
spinbox2.place(x=280, y=240)

button3 = Button(window, text="Submit Order", bg="pink") #statement
button3.place(x=190, y=520)

spinbox3=Spinbox(window,values=("Limca","Orange Juice","Apple Juice","Normal Water"),width=30)
spinbox3.place(x=50, y=360)

spinbox4=Spinbox(window,from_=1, to=5)
spinbox4.place(x=280, y=360)



spinbox5=Spinbox(window,values=("Chocolate Cake","Caramel Sundae","Chocolate Mcflurry","Brown Muffin","Sugar-coated Donut"),width=30)
spinbox5.place(x=50, y=480)

spinbox6=Spinbox(window,from_=1, to=5)
spinbox6.place(x=280, y=480)


button1 = Button(window, text="Close", background="white",command=window.destroy)
button1.place(x=0, y=0)



def display():
    # get quantities
    global price1,price2,price3
    email= entry1.get()
    password= entry2.get()
    meal1=spinbox1.get()
    meal11=(int(spinbox2.get())) #
    meal2=spinbox3.get()
    meal22=(int(spinbox4.get()))
    meal3=spinbox5.get()
    meal33=(int(spinbox6.get()))
     
    if (meal11=="Chicken Sandwich"):
        price1=100

        if (meal1=="Chicken Sandwich") and (meal11==1):
            price1=100
        elif (meal1=="Chicken Sandwich") and (meal11==2):
            meal11=price1+10
        elif (meal1=="Chicken Sandwich") and (meal11==3):
            price1=price1+20
        elif (meal1=="Chicken Sandwich") and (meal11==4):
            price1=price1+30
        elif (meal1=="Chicken Sandwich") and (meal11==5):
            price1=price1+40
        elif (meal1=="Chicken Sandwich") and (meal11==6):
            price1=price1+50
        elif (meal1=="Chicken Sandwich") and (meal11==7):
            price1=price1+60
        elif (meal1=="Chicken Sandwich") and (meal11==8):
            price1=price1+70
        elif (meal1=="Chicken Sandwich") and (meal11==9):
            price1=price1+80
        elif (meal1=="Chicken Sandwich") and (meal11==10):
            price1=price1+100
    
        if (meal1=="Chicken Burger") and (meal11==1):
            price1=150
        elif (meal1=="Chicken Burger") and (meal11==2):
            price1=price1+10
        elif (meal1=="Chicken Burger") and (meal11==3):
            price1=price1+20
        elif (meal1=="Chicken Burger") and (meal11==4):
            price1=price1+30
        elif (meal1=="Chicken Burger") and (meal11==5):
            price1=price1+40
        elif (meal1=="Chicken Burger") and (meal11==6):
            price1=price1+50
        elif (meal1=="Chicken Burger") and (meal11==7):
            price1=price1+60
        elif (meal1=="Chicken Burger") and (meal11==8):
            price1=price1+70
        elif (meal1=="Chicken Burger") and (meal11==9):
            price1=price1+80
        elif (meal1=="Chicken Burger") and (meal11==10):
            price1=price1+100

        if (meal1=="Veg Sandwich") and (meal11==1):
            price1=100
        elif (meal1=="Veg Sandwich") and (meal11==2):
            price1=price1+10
        elif (meal1=="Veg Sandwich") and (meal11==3):
            price1=price1+20
        elif (meal1=="Veg Sandwich") and (meal11==4):
            price1=price1+30
        elif (meal1=="Veg Sandwich") and (meal11==5):
            price1=price1+40
        elif (meal1=="Veg Sandwich") and (meal11==6):
            price1=price1+50
        elif (meal1=="Veg Sandwich") and (meal11==7):
            price1=price1+60
        elif (meal1=="Veg Sandwich") and (meal11==8):
            price1=price1+70
        elif (meal1=="Veg Sandwich") and (meal11==9):
            price1=price1+80
        elif (meal1=="Veg Sandwich") and (meal11==10):
            price1=price1+100
        
        if (meal1=="Nuggets") and (meal11==1):
           price1=80
        elif (meal1=="Nuggets") and (meal11==2):
            price1=price1+10
        elif (meal1=="Nuggets") and (meal11==3):
            price1=price1+20
        elif (meal1=="Nuggets") and (meal11==4):
            price1=price1+30
        elif (meal1=="Nuggets") and (meal11==5):
            price1=price1+40
        elif (meal1=="Nuggets") and (meal11==6):
            price1=price1+50
        elif (meal1=="Nuggets") and (meal11==7):
            price1=price1+60
        elif (meal1=="Nuggets") and (meal11==8):
            price1=price1+70
        elif (meal1=="Nuggets") and (meal11==9):
            price1=price1+80
        elif (meal1=="Nuggets") and (meal11==10):
            price1=price1+100
    

    if meal2=="Limca":
        price2=50
        if (meal2=="Limca") and (meal22==1):
           price2=50
        elif (meal2=="Limca") and (meal22==2):
            price2=price2+5
        elif (meal2=="Limca") and (meal22==3):
            price2==price2+10
        elif (meal2=="Limca") and (meal22==4):
            price2=price2+15
        elif (meal2=="Limca") and (meal22==5):
            price2=price2+20

        if (meal2=="Orange Juice") and (meal22==1):
            price2=100
        elif (meal2=="Orange Juice") and (meal22==2):
            price2=price2+15
        elif (meal2=="Orange Juice") and (meal22==3):
            price2=price2+30
        elif (meal2=="Orange Juice") and (meal22==4):
            price2=price2+45
        elif (meal2=="Orange Juice") and (meal22==5):
            price2=price2+60
    
        if (meal2=="Apple Juice") and (meal22==1):
            price2=100
        elif (meal2=="Apple Juice") and (meal22==2):
            price2=price2+15
        elif (meal2=="Apple Juice") and (meal22==3):
            price2=price2+30
        elif (meal2=="Apple Juice") and (meal22==4):
            price2=price2+45
        elif (meal2=="Apple Juice") and (meal22==5):
            price2=price2+60

        if (meal2=="Normal water") and (meal22==1):
            price2=10
        elif (meal2=="Normal water") and (meal22==2):
            price2=price2+10
        elif (meal2=="Normal water") and (meal22==3):
            price2=price2+20
        elif (meal2=="Normal water") and (meal22==4):
            price2=price2+30
        elif (meal2=="Normal water") and (meal22==5):
            price2=price2+40

    if (meal3=="Chocolate Cake"):
        price3=100
        
        if (meal3=="Chocolate Cake") and (meal33==1):
            price3=price3+20
        elif (meal3=="Chocolate Cake") and (meal33==2):
            price3=price3+40
        elif (meal3=="Chocolate Cake") and (meal33==3):
            price3=price3+60
        elif (meal3=="Chocolate Cake") and (meal33==4):
            price3=price3+80
        elif (meal3=="Chocolate Cake") and (meal33==5):
            price3=price3+100
        
        if (meal3=="Caramel Sundae") and (meal33==1):
            price3=80
        elif (meal3=="Caramel Sundae") and (meal33==2):
            price3=price3+20
        elif (meal3=="Caramel Sundae") and (meal33==2):
            price3=price3+20
        elif (meal3=="Caramel Sundae") and (meal33==2):
            price3=price3+20
        elif (meal3=="Caramel Sundae") and (meal33==2):
            price3=price3+20

        if (meal3=="Chocolate Mcflurry") and (meal33==1):
            price3=120
        elif (meal3=="Chocolate Mcflurry") and (meal33==2):
            price3=price3+20
        elif (meal3=="Chocolate Mcflurry") and (meal33==2):
            price3=price3+20
        elif (meal3=="Chocolate Mcflurry") and (meal33==2):
            price3=price3+20
        elif (meal3=="Chocolate Mcflurry") and (meal33==2):
            price3=price3+20

        if (meal3=="Brown Muffin") and (meal33==1):
            price3=50
        elif (meal3=="Brown Muffin") and (meal33==2):
            price3=price3+20
        elif (meal3=="Brown Muffin") and (meal33==2):
            price3=price3+20
        elif (meal3=="Brown Muffin") and (meal33==2):
            price3=price3+20
        elif (meal3=="Brown Muffin") and (meal33==2):
            price3=price3+20

        if (meal3=="Sugar-coated Donut") and (meal33==1):
            price3=50
        elif (meal3=="Sugar-coated Donut") and (meal33==2):
            price3=price3+20
        elif (meal3=="Sugar-coated Donut") and (meal33==2):
            price3=price3+20
        elif (meal3=="Sugar-coated Donut") and (meal33==2):
            price3=price3+20
        elif (meal3=="Sugar-coated Donut") and (meal33==2):
            price3=price3+20


    totalcost = price1 +price2 +price3
    textbox.delete("1.0", END)  # clear previous result
    textbox.insert(END, f"Your total cost is ₹{totalcost}") #f=format. 

textbox = Text(window, height=3, width=40)
textbox.place(x=190, y=570)

button2 = Button(window, text="Total Cost", background="yellow",command=display)
button2.place(x=30, y=550)
                

        

    
    
    
    
    

    
    
    
    
    
    
    
    
    

    
    
    

    
       

    
    



    


window.mainloop()
