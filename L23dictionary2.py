cars={"Porshe":"red","Audi":"Black","Mercedes":"White","BMW":"Blue","Dodge":"blue","lamborgini":"green"}
# to print all the keys
print(cars.keys())
# to print all the values
print(cars.values())
#to print both
print(cars.items())

#print keys and values individually
for i,j in cars.items():
    print(i,j)

#get function: used to retrieve the value of the key
carname=input("Enter the car name")
print(cars.get(carname))