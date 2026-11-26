with open("tasks.txt", "w") as f:
    f.write("Study Python\n")
    f.write("Practice lambdas\n")
    f.write('iam the best\n')
with open ('tasks.txt', 'r')as f:
    text= f.read()
print (text)
with open('tasks.txt''r')as f:
    for line in f:
        print (line.strip())
with open ('tasks.txt', 'a')as f:
    f.write('iam bigger \n')