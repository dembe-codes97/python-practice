class BankAccount:
    def __init__(self,owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        if amount <= 0:
            print('amount must be more than 0')
        else:
            self.balance = self.balance + amount
            print('Deposited: ', amount,'ugx')
    def show(self):
        print(self.owner, 'Has:',self.balance,'ugx' )
    def withdraw(self,amount):
        if amount <= 0:
            print('amount must be more than 0')
        elif amount > self.balance:
            print('Not enough money')
        else:
            self.balance = self.balance - amount
            print('withdrew',amount,'ugx')
account = BankAccount('jimmy', 0)
try:
    amount = int(input('Enter amount to deposit: '))
    account.deposit(amount)
except ValueError:
    print('Please enter a number')
try:
    amount = int(input('Enter amount withdraw: '))
    account.withdraw(amount)
except ValueError:
    print('Please enter a number')
account.show()

class SavingsAccount(BankAccount):
    def __init__(self,owner,balance,interest_rate):
        super().__init__(owner,balance)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.deposit(interest)
    def withdraw(self,amount):
        if self.balance - amount < 10:
            print('withdrawal blocked balance should not be less than 10')
        else:
            super().withdraw(amount)
account_1 = SavingsAccount('jimmy', 100, 0.2)
account_1.add_interest()
print(account_1.balance)
account = SavingsAccount('jimmy', 100, 0.2)
account.withdraw(50)    # allowed, balance 50
account.withdraw(45)    # blocked, balance stays 50
account.withdraw(40)    # allowed, balance exactly 10
print(account.balance)