numbers = [1,2,3,4,5,6,7,8,9,10]
doubles = [n*2 for n in numbers]
print(doubles)
temps = [22,35,18,40,29]
above = [n for n in temps if n >= 25]
print(above)
words = ['python', 'ai', 'code', 'data']
clean = [word.strip().upper()for word in words]
print(clean)
prices = [12.5, 8, 30, 5.75]
discount = [p-(p*0.1) for p in prices]
print (discount)
words = ['python', 'ai', 'code', 'data']
word_length = {name: len(name) for name in words}
print(word_length)
#[what_to_keep  for item in collection  if condition]
#[give me n*n   for  item in prices if n>60]
numbers = range(1,21)
even_numbers = [n*n for n in numbers if n % 2 ==0]
print (even_numbers)