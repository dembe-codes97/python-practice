import math
import random
import datetime
import helpers
print(helpers.greet('dembe'))
print(helpers.double(4))
today = datetime.date.today()
print(today)
print(today.year)
print(today.month)
print(today.day)
print(math.sqrt(64))
print(random.randint(1,100))
names =['omar', 'sara', 'eddy', 'joel', 'jimmy']
winner = random.choice(names)
print('winner is:', winner)