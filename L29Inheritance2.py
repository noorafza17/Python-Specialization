class Automobiles:
    def __init__(self,wheeler,windows,colour):
        self.wheeler=wheeler
        self.windows=windows
        self.colour=colour
    def display(self):
        print(self.wheeler,self.windows,self.colour)
mycar= Automobiles(4,4,"black")
mycar.display()

class Cars(Automobiles):
    def __init__(self,wheeler,windows,colour,model,company):
        Automobiles.__init__(self,wheeler,windows,colour)
        self.model=model
        self.company=company
    def details(self):
        print(self.wheeler,self.windows,self.colour,self.model,self.company)
hyundai = Cars(4,True,"White",2024,"hyundai")
hyundai.details()
