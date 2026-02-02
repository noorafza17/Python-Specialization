#Dictinary is a data structure which stores group values. It is divided into two parts: Keys:Values

groceries={"fruits":5,"vegies":7,"cleaning":6,"school":3,"clothes":2}
print(groceries)
#to check the data types 
print(type(groceries))

#to update the value
groceries["chocolates"]=13
print(groceries)

#to know how many items are there 
print(len(groceries))
groceries["school"]=1
print(groceries)

#to delete something
groceries.pop("cleaning")
print(groceries)

