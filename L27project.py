class Dog:
    colour="black"
    size="200"
    good_health=True

    def walk(self):
        print("This dog can walk perfectly")

germanshepherd=Dog()
goldenretriever=Dog()

germanshepherd.walk()
print(germanshepherd.colour)
print(goldenretriever.size)
print(germanshepherd.good_health)