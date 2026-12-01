from abc import ABC, abstractmethod
class Account(ABC):

    balance = 0

    @abstractmethod
    def deposite(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def check_balance(self):
        print(f"Your balance is {self.balance}")
    
class Saving(Account):

    def deposite(self, amount):
        Account.balance += amount

    def withdraw(self, amount):
        if amount > Account.balance:
            Account.balance -= amount

class Loan(Account):

    def deposite(self, amount):
        if amount > Account.balance:
            Account.balance = 0
            print(f"You've deposited whole loan amount and returned amount {amount - Account.balance}")
        else:
            Account.balance -= amount
        

    def withdraw(self, amount):
        Account.balance += amount

s = Saving()
s.check_balance()
s.deposite(5000)
s.check_balance()

l = Loan()
l.withdraw(10000)
l.check_balance()