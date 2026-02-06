class Cars:
    def __init__(self,colour,highestspeed,fastcar,numberofdoors):
        windows="rectangle"
        tyres="round"
        self.colour=colour
        self.highestspeed=highestspeed
        self.fastcar=fastcar
        self.numberofdoors=numberofdoors
        
    
    def goodstate(self):
        print("This car is in good state")

audi=Cars("black",200,False,4)
ferrari=Cars("green",250,True,2)
dodge=Cars("red",250,True,2)
porsche=Cars("white",300,True,2)
koleos=Cars("Blue",120,False,4)

audi.goodstate()
ferrari.goodstate()
dodge.goodstate()
porsche.goodstate()
koleos.goodstate()


print(audi.colour)
print(audi.highestspeed)
print(audi.fastcar)
print(audi.numberofdoors)

print(ferrari.colour)
print(ferrari.highestspeed)
print(ferrari.fastcar)
print(ferrari.numberofdoors)

print(dodge.colour)
print(dodge.highestspeed)
print(dodge.fastcar)
print(dodge.numberofdoors)

print(porsche.colour)
print(porsche.highestspeed)
print(porsche.fastcar)
print(porsche.numberofdoors)

print(koleos.colour)
print(koleos.highestspeed)
print(koleos.fastcar)
print(koleos.numberofdoors)
    