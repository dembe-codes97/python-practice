try:
    num = int(input('Enter number: '))
    print (10/ num)
except ValueError:
    print('Thats not a Number')
except ZeroDivisionError:
    print('Not Divisible by Zero')
finally:
    print('Done')
try:
    age = int(input('Enter your age: '))
    result = age + 1
    print('Next year you will be: ',result)
except ValueError:
    print('Please Enter a number like 22 ')