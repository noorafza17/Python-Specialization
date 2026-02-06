class Mobile:
    def __init__(self,colour,camera,screen,weight,):
        shape="recatangle"
        self.colour=colour
        self.camera=camera
        self.screen=screen
        self.weight=weight
    
    def makecalls(self):
        print("This phone can make calls.")

galaxy=Mobile("black",180,5,70)
iphone=Mobile("purple",200,8,80)
samsung=Mobile("white",150,4,60)

print(galaxy.weight)
print(galaxy.colour)
iphone.makecalls()
print(samsung.camera)
print(iphone.camera)
print(samsung.screen)
galaxy.makecalls()
samsung.makecalls()
