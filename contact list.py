import datetime
def logger(func):
    def wrapper(*args):
        with open('log.txt', 'a') as f:
            f.write(func.__name__ + ' ran at ' + str(datetime.datetime.now()) + '\n')
        return func(*args)

    return wrapper
class ContactBook:
    def __init__(self):
        self.contacts = []
    @logger
    def add_contact(self,name,phone):
        self.contacts.append((name,phone))
        print('Added:',name,phone)
    def show_contacts(self):
        for c in self.contacts:
            print('-',c[0],c[1])
    def save_contacts(self):
        with open('contacts.txt','w') as f:
            for c in self.contacts:
                f.write(c[0]+','+c[1]+'\n')
    def load_contacts(self):
        try:
            with open('contacts.txt','r')as f:
                for line in f:
                    name,phone = line.strip().split(',')
                    self.contacts.append((name,phone))
        except FileNotFoundError:
            print('File not exist')
    @logger
    def search(self,text):
        found = False
        for c in self.contacts:
            if text.lower() in c[0].lower():
                print('-',c[0],c[1])
                found = True
        if not found:
            print('Not found')
book=ContactBook()
book.load_contacts()
while True:
    print('\n1=add contact, 2=show contacts, 3=search, 4=quit')
    choice = input('Enter choice: ')
    if choice == '1':
        name = input('Enter name: ').strip()
        phone = input('Enter phone: ').strip()
        if ',' in name or ',' in phone:
            print('Please do not use commas')
            continue
        book.add_contact(name,phone)
        book.save_contacts()
    elif choice == '2':
        book.show_contacts()
    elif choice == '3':
        text = input('search name: ')
        book.search(text)
    elif choice == '4':
        print('GOODBYE')
        break
    else:
        print('enter 1, 2, 3 or 4')

