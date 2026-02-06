class Bank:
    __balance=1000

    def __mybank(self):
        print("This is my bank")
    def hello(self):
        print("My bank balance is",Bank.__balance)
hdfc= Bank()
hdfc.hello()
hdfc.__mybank()

