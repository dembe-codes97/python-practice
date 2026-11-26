import time
import datetime
def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print('Took', end-start, 'seconds')
    return wrapper

def logger(func):
    def wrapper():
        with open('log.txt', 'a') as f:
            f.write(func.__name__ + ' ran at ' + str(datetime.datetime.now()) + '\n')
        func()
    return wrapper

@timer
@logger
def count_to_million():
    total = 0
    for n in range(1000000):
        total = total + n
    print('Total:', total)

count_to_million()