#software

def hotelcost(days):
    return 140*days

def ticketcost(city):
    if city=="portugal":
        return 170
    elif city=="italy":
        return 200
    elif city=="Brazil":
        return 250
    elif city=="Argentina":
        return 230
    elif city=="Japan":
        return 270
    else:
        print("Choose the right option")

def sightseeingcar(days):
    if days>5:
        return 50*days-20
    elif days>3:
        return 50*days-10
    else:
        return 50*days
    

def tripcost(days,city):
    return hotelcost(days)+ticketcost(city)+sightseeingcar(days)
print(tripcost(7,"italy"))


city=input("Which city do you want to travel?-portugal,italy,Brazil,Argentina,Japan")
days=int(input("How many days do you want to travel?"))
print("Your total travel cost is:")
answer=tripcost(days,city)
print(answer)