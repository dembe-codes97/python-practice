names = ['dembe','eddy','diran']
it = iter(names)
print(next(it))
print(next(it))
print(next(it))
def count_up(limit):
    n=1
    while n <= limit:
        yield n
        n = n + 1
for number in count_up(5):
    print(number)
def greetings(name):
    for name in name:
        yield 'hello, ' + name
for message in greetings(['dembe','diran','eddy']):
    print(message)


def read_lines(filename):
    with open (filename, 'r')as f:
        for line in f:
            yield line.strip()
for line in read_lines('expenses.txt'):
    print(line)


def lines_with(filename, word):
    with open (filename, 'r')as f:
        for line in f:
            if word.lower() in line.lower():
                yield line.strip()
for line in lines_with('expenses.txt', 'zowi'):
    print(line)
def big_expenses(filename,limit):
    with open (filename, 'r')as f:
        for line in f:
            item, amount = line.strip().split(',')
            amount = int(amount)
            if amount > limit:
                yield item,amount
total = 0
for item, amount in big_expenses('expenses.txt', 10000):
    print(item, amount)
    total = total + amount
print('total is: ', total)
