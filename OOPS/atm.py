# create a class ATM
# describe the methods
# ====================
# method_1 should accept the name,balance
# method_2 for deposit the amount
# method_3 for amount withdrawl
# method_4 for display the name,current balance

class ATM():
    def get_details(self,name,balance):
        self.name = name
        self.balance = balance
        print(f"the user {name} has been added sucessifully")
    def deposit(self,amount):
        self.balance += amount
        print(f"{amount} has be deposited successfully")
    def withdrawal(self,amount):
        if amount > self.balance:
            print("insufficient balance")
        else:
            self.balance -= amount
            print("withdrawal successfull")
    def display(self):
        print(f"haii {self.name} ur account balance is {self.balance}")
obj1 = ATM()
obj1.get_details(name="asmi",balance=5000)
obj1.deposit(1000)
obj1.withdrawal(500)
obj1.display()