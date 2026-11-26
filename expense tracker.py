class ExpenseTracker:
    def __init__(self):
        self.expenses = []
    def add_expenses(self, item, amount):
        self.expenses.append((item, amount))
        print ('Added:',item,amount,'ugx')
    def show(self):
        for p in self.expenses:
            print('-',p[0],p[1],'ugx')
    def total(self):
        total = 0
        for p in self.expenses:
            total= total + p[1]
        return total
    def save(self):
        with open('expenses.txt', 'w')as f:
            for p in self.expenses:
                f.write(p[0]+','+str(p[1])+'\n')
    def load(self):
        try:
            with open('expenses.txt', 'r') as f:
                for line in f:
                    item, amount = line.strip().split(',')
                    self.expenses.append((item, int(amount)))
        except FileNotFoundError:
            print('No expenses saved yet')
tracker = ExpenseTracker()
tracker.load()
while True:
    print ('\n1 = add expense, 2 = show,3 = total, 4 = quit')
    choice = input('choose: ')
    if choice == '1':
        item = input('Enter item: ')
        if ',' in item:
            print('Please do not use commas in the item')
            continue
        try:
            amount = int(input('Enter amount: '))
            tracker.add_expenses(item, amount)
            tracker.save()
        except ValueError:
            print ('Please Enter a number')
    elif choice == '2':
        tracker.show()
    elif choice == '3':
        print ('Total: ', tracker.total())
    elif choice == '4':
        print ('Have a good day! zowi4')
        break
    else:
        print ('Please Enter 1, 2, 3 or 4')

