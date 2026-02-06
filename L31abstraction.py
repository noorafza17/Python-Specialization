#abstraction is when you have a parent class and that parent has many children and every child have the same name 
#of function but they will work differently.
class Animal:
    def talk(self):
        print("This is parent class function")
        #pass #do nothing
class Humans(Animal):
    var="word"
    def talk(self):
        print("Humans speak words")
males=Humans()
males.talk()
class Cat(Animal):
    def talk(self):
        print("Cat meows")
Turkish=Cat()
Turkish.talk()
class Dog(Animal):
    def talk(self):
        print("Dog Barks")
GermanShephard=Dog()
GermanShephard.talk()
class Birds(Animal):
    def talk(self):
        print("Birds Chirp")
Parrot=Birds()
Parrot.talk()
