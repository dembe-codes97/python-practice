import random
import datetime
class   Quiz:
    def __init__(self):
        self.questions = [['what is capital city of Uganda?', 'Kampala'],
                          ['what is my favorite colour?', 'sky blue'],
                          ['Another name for Uganda?','Pearl'],
                          ['who owns serena hotel?', 'sudir'],
                          ['Another name for ronaldo?','ronaldo']
                          ]
        self.score = 0
    def play(self):
        random.shuffle(self.questions)
        for p in self.questions:
            self.random_question = p
            print(p[0])
            self.answer()
    def answer(self):
        answer = input('Enter your answer: ')
        if answer.lower().strip() == self.random_question[1].lower():
            print('Correct!')
            self.score = self.score + 1
        else:
            print('sorry!,incorrect')
    def show(self):
        print('your score is:', self.score, 'out of', len(self.questions))
        percentage = self.score / len(self.questions) * 100
        print('Percentage: ', percentage)
        if percentage >= 60:
            print('you win')
        else:
            print('you lose')
    def save (self, name):
        with open('scores.txt', 'a')as f:
            f.write(name +','+ str(self.score)+',' + str(datetime.date.today()) + '\n')
while True:
    print('\n 1 = PLAY, 2 = SCORES, 3 = QUIT')
    choice = input('ENTER CHOICE: ')
    if choice == '1':
        name = input('ENTER YOUR NAME: ')
        player=Quiz()
        player.play()
        player.show()
        player.save(name)
    elif choice == '2':
        try:
            with open('scores.txt', 'r')as f:
                for line in f:
                    print(line.strip())
        except FileNotFoundError:
            print('No Scores Yet')
    elif choice == '3':
        print('Goodbye!, Have a nice day!')
        break
    else:
        print('Please Enter 1, 2 or 3')
        continue
