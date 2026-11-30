class BankAccount:
    def __init__(self,name,bal):
        self.name=name
        self.__bal=bal


    def get_bal(self):
        return self.__bal

    def set_bal(self,val):
        if val>1:
            self.__bal=val
        else:
            print("no negative balance is allowed")

    def deposit(self,val):
        if val>1:
            self.__bal=self.__bal+val
        else:
            print("invalid deposit")

    def display(self):
        print("account holder: ",self.name)
        print("balance: ",self.__bal)

a1=BankAccount("Atharv",90000)
a1.display()
a1.set_bal(80000)
a1.display()
a1.deposit(5000)
a1.display()