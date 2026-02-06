class Computers:
    __price=10000

    def __myprice(self):
        print("This is the price of the Computer")
    
    def hello(self,price):
        print("The price of the computer is",price)

IOS= Computers()
print(IOS.hello(500))
print(IOS.__myprice())