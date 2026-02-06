class Person:
    def __init__(self,name,gender,age):
        self.name=name
        self.gender=gender
        self.age=age
    def display(self):
        print(self.name,self.gender,self.age)
noor= Person("Noor","Female",15)
noor.display()

#Child Class inheritance from parent Person

class Student(Person):
    def __init__(self,name,gender,age,grade,subject,school):
        Person.__init__(self,name,gender,age)
        self.grade=grade
        self.subject=subject
        self.school=school
    def details(self):
        print(self.name,self.gender,self.age,self.grade,self.subject,self.school)

asra= Student("Asra","Female",15,9,"Mathematics","DPS School")
asra.display()
asra.details()
