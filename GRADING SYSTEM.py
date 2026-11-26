print('THE GRADING SYSTEM')
def grading(mark):
    if mark > 90:
        return 'A'
    elif mark > 80:
        return 'B'
    elif mark > 70:
        return 'C'
    elif mark > 60:
        return 'D'
    else:
        return 'F'

name = input ('ENTER YOUR NAME HERE: ')
marks = {'ENGLISH' : int (input('ENTER YOUR ENGLISH MARKS: ')),
        'HISTORY' : int (input('ENTER YOUR HISTORY MARKS: ')),
        'COMMERCE' : int(input('ENTER YOUR COMMERCE MARKS: ')),
        'PHYSICS' : int(input('ENTER YOUR PHYSICS MARKS: '))
         }
for subject, mark in marks.items():
    grade = grading(mark)
    print(subject, mark, grade)
