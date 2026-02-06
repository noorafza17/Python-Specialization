class Mydictionary:
    def __init__(self,word,meanings):
        self.word=word
        self.meanings=meanings
    def checkmeaning(self):
        return (self.word+" "+self.meaning)
    

database=[]
print("Welcome to my dictionary")

while True:
    word=input("Enter the word you want to add in the dictionary")
    meanings=input("Enter the words meaning")
    
    database.append((word,meanings))
    option=input("Do you want to countinue adding words y/n")
    if option=="n":
        break

print("here is your dictinary")
for i in database:
    print(i)

