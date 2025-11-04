class Bank:
    def __init__(self, name, ibalance, pin):
        self.name = name
        self.ibalance = ibalance
        self.__pin = pin
        self.accountStatus = True
        self.ATMcardrequestStatus = False
        self.CheckBookrequestStatus = False

    def __Pincheck(self, pin):
        return self.__pin == pin

    def checkBalance(self, pin):
        if self.accountStatus:
            if self.__Pincheck(pin):
                print(f"The balance is {self.ibalance}")
            else:
                print("Incorrect PIN")
        else:
            print("Your account is not active. Please activate it first.")

    def __removeAmount(self, amount):
        if amount <= self.ibalance:
            self.ibalance -= amount
            print(f"The amount {amount} is withdrawn. The balance is {self.ibalance}")
        else:
            print("The amount exceeds the available balance")

    def withdrawFunds(self, pin, amount):
        if self.accountStatus:
            if self.__Pincheck(pin):
                self.__removeAmount(amount)
            else:
                print("You entered the wrong PIN")
        else:
            print("Your account is not active. Please activate it first.")

    def __Addamount(self, addamount):
        if addamount > 0:
            self.ibalance += addamount
            print(f"The amount {addamount} is added. The balance is {self.ibalance}")
        else:
            print("Add amount must be greater than 0")

    def DepositFunds(self, pin, addamount):
        if self.accountStatus:
            if self.__Pincheck(pin):
                self.__Addamount(addamount)
            else:
                print("You entered the wrong PIN")
        else:
            print("Your account is not active. Please activate it first.")

    def ATMcardrequest(self):
        if self.accountStatus:
            if not self.ATMcardrequestStatus:
                self.ATMcardrequestStatus = True
                print("The ATM card request is accepted. Please wait for some time.")
            else:
                print("You already have an ATM card.")
        else:
            print("Your account is not active. Please activate it first.")

    def Checkbookrequest(self):
        if self.accountStatus:
            if not self.CheckBookrequestStatus:
                self.CheckBookrequestStatus = True
                print("Your checkbook request is approved.")
            else:
                print("You already have a checkbook request.")
        else:
            print("Your account is not active. Please activate it first.")

    def freezeAccount(self):
        if not self.accountStatus:
            print("Your account is already frozen.")
        else:
            self.accountStatus = False
            print("Your account has been frozen.")

    def UnfreezeAccount(self):
        if not self.accountStatus:
            self.accountStatus = True
            print("Your account has been unfrozen.")
        else:
            print("Your account is already active.")

class Savings(Bank):
    def __init__(self, name, ibalance, pin):
        super().__init__(name, ibalance, pin)


class Business(Bank):
    def __init__(self, name, ibalance, pin):
        super().__init__(name, ibalance, pin)

    def showBalance(self, pin):
        super().checkBalance(pin)

    def withdrawFunds(self, pin, amount):
        super().withdrawFunds(pin, amount)
    
    def Checkbookrequest(self):
        super().Checkbookrequest()
    
savingsuser = Savings("Ram", 1300, 1234)
savingsuser.checkBalance(1234)
savingsuser.withdrawFunds(1234, 1200)
savingsuser.DepositFunds(1234, 300)
savingsuser.ATMcardrequest()

businessuser = Business("Cotton", 50000, 4321)
businessuser.showBalance(4321)
businessuser.withdrawFunds(4321,1300)
businessuser.Checkbookrequest()
