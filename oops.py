class Bank_Atm:
    def __init__ (self) :
        self.bal=0
        self.pin=""
        self.Menu()
    def Menu(self):
        options=input('''
        1. Set Balance
        2. Set Pin             
        3. Check Balance             
        4. Withdrawal              
        5. Press 5 for exit''')

        if options=="1":
            self.set_balance()
        elif options=="2":
            self.set_pin()
    def set_balance(self):
        amount=float(input("Enter amount you want to deposit :"))
        self.bal=amount
        self.Menu()
    def set_pin(self):
        new_pin=input("Enter pin number :")
        self.pin=new_pin
        print("Pin change succesfully")
        self.Menu
        

B1=Bank_Atm()
B1.pin
                      
    