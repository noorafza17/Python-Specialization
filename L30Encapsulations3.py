class Cars:
    def __init__(self,colour,model,windows):
        self.colour=colour
        self.model=model
        self.windows=windows
    def __speed(self):
        print("The maximum speed is 200")

Audi= Cars("black",2025,2)
print(Audi.colour)
print(Audi.model)
print(Audi.windows)
print(Audi.__speed())
