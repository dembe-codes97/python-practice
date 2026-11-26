emails = ['a@x.com', 'b@x.com', 'a@x.com', 'c@x.com']
unique_emails = set (emails)
print (len(unique_emails))
team_A ={'sara', 'omar', 'lina'}
team_B ={'omar', 'noor'}
print(team_A & team_B)
print(team_A - team_B)

adding_10 = lambda x : x + 10
print(adding_10(5))

scores = [45, 78, 92, 60, 55]
print(list(filter(lambda f : f >= 60 , scores)))

cities = ['kuwait', 'doha', 'muscat']
print(sorted(cities, key = lambda city : len(city)))

squares = [1, 2, 3, 4]
print(list(map(lambda n : n * n, squares)))
# sets are mostly used for removing duplicates from a list
# sets have no position meaning you cant call a specific [] position in a set
#guests.add ('ian') adds ian in a set
#len(guests) counts how many
#guests.discard('eddy') removes eddy
#print('ali' in guests) checks if ali is in the set true or false

#lambdas program
#1 logic (what you exactly want)
#2lambda expression
#method
#group type
#then it should be from upto down
#bonus trick in lambda is eg lambda x : x+2 means take x and bring back x + 2
nums = [3, 1, 3, 2, 1, 5, 2]
print(sorted(set(nums)))
a = {'ali', 'Sara', 'Omar'}
b = {'Sara', 'lina', 'Noor'}
print(a | b)
print(a & b)
print(a - b)

words = ['Python', 'python', 'PYTHON', 'Java', 'java']
uniqueWords = set ()
for i in words:
    uniqueWords.add(i.lower())
print(uniqueWords)
allowed = {'sara', 'omar'}
name = input ('ENTER YOUR NAME HERE: ')
if name in allowed:
    print('Access granted')
else:
    print('Access denied')

tripple = lambda x : x*3
print(tripple(7))

area = lambda width, height : width*height
print(area(4,5))
names = ['sara', 'omar', 'AI', 'Noor']
print(sorted(names, key = lambda name : len(name)))
#using range
print(list(filter(lambda x: x % 2==0,range(1,21))))
#using map
nems = [10,25,40]
print(list(map(lambda x : x + (x*0.15), nems)))
#sorting from high to low
students = [('sara', 85), ('omar', 62), ('lina', 91), ('noor', 58)]
print(sorted(students, key = lambda p : p[1], reverse =  True))
#adding filter to a sorted list
sorted_students = (sorted(students, key = lambda p : p[1], reverse = True))
passed =list(filter(lambda v : v[1]>60, sorted_students))
#printing positions
for p in passed:
    print(p[0])