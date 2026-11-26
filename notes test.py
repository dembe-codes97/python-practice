choices= input ('1 = whats on your mind: , 2 = read a note: ')
if choices == '1':
    note = input('write whats on your mind today: ')
    with open ('life.txt' , 'a') as f:
        f.write(note +'\n')
        print('note saved')
elif choices == '2':
    try:
        with open ('life.txt','r') as f:
             for line in f:
                print(line.strip())
    except FileNotFoundError:
            print('No notes yet, add one first')
else:
    print('Enter 1 or 2')

