class Student:
    def __init__(self,name,score):
        self.name = name
        self.score = score
    def greet(self):
        print ('Hi Iam', self.name)
    def passed (self):
        return self.score >=60
    def show(self):
        print(self.name, 'scored:', self.score)
s1 = Student ('eddy', 89)
s2 = Student ('jimmy', 58)
s1.show()
print('Result =',s1.passed(), ',NB True means passed, False means failed')
s2.show()
print('Result =',s2.passed(), ',NB True means passed, False means failed')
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