shoping = ['milk', 'eggs', 'bread', 'rice']
for item in shoping:
    print('I need to buy:', item)

for number in range(7):
    print('day', number + 1)
battery = 0
while battery < 100:
    print('battery level is ', battery)
    battery = battery + 20
print('battery is full')

scores = [45, 80, 62, 90, 30, 75, 50]
for score in scores:
    if score >= 50:
        print(score, 'PASS')
    else:
        print(score, 'FAIL')

total = 0
PRICE = [12, 5, 8, 20, 3]
for item in PRICE:
    total = total + item
print('TOTAL IS', total)

prices = [5, 12, 8, 20, 3]
total = 0
for item in prices:
    total = total + item
print('TOTAL IS', total)
for item in prices:
    print('Item price is', item)

count = 1  # 1. a starting number

while count < 6:  # 2. keep going while this is true
    print(count)
    count = count + 1  # 3. change the number, so the loop eventually stops
print('finished')


def say_goodbye():
    print('goodbye')


say_goodbye()
say_goodbye()


def greet(name):
    print('goodmorning', name)


greet('eddy')
greet('dembe')


def multiply(a, b):
    return a * b


result = multiply(2, 6)
print(result)


def total_price(prices):
    total = 0
    for item in prices:
        total = total + item
    return total


print(total_price([5, 12, 8, 20, 3]))


def is_even(number):
    if number % 2 == 1:
        return False
    else:
        return True


print(is_even(4))
print(is_even(5))


def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"


print(get_grade(95))
print(get_grade(87))
print(get_grade(29))
print(get_grade(71))
print(get_grade(50))

product = {"name": "laptop",
           "price": 20,
           "quantity": 1}
print(product['name'])
product['color'] = 'black'
print(product['color'])
for key, value in product.items():
    print(key, '--->', value)

size = (20, 40)
width, height = size
print(width)
print(height)


def total_cost(product):
    return product['price'] * product['quantity']


print(total_cost(product))


def show_product(product):
    print(product['name'], 'costs', product['price'], 'and we have', product['quantity'])

dimensions=(30, 15)
width, height = dimensions
area = width * height
width , height = (30,5)
print(area)