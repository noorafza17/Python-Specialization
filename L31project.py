class Ferrari:
    def maxspeed(self):
        print("Max Speed of Ferrari is 340km/h")
    def fuel_type(self):
        print("Ferrari's fuel type is petrol(gasoline)")
class BMW:
    def maxspeed(self):
        print("Max Speed of BMW is 190km/h")
    def fuel_type(self):
        print("BMW's fuel type is premium unleaded petrol")


ferrari=Ferrari()
bmw=BMW()

for i in (ferrari,bmw):
    i.maxspeed()
    i.fuel_type()