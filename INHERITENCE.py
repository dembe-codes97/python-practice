class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        print(self.name,'makes a sound')

class Dog(Animal): #overide
    def speak(self):
        print(f'{self.name} says woof')
dog = Dog('max')
dog.speak()

class Cat(Animal):#overide
    def speak(self):
        print(f'{self.name} says meow')
cat = Cat('lyn')
cat.speak()

class Bird(Animal): #extra atributes
    def __init__(self, name, can_fly):
        super().__init__(name)
        self.can_fly = can_fly
    def info(self):
        print(f'{self.name} can fly: {self.can_fly}')

bird = Bird('tweety', True)
bird.info()
creature = Animal('creature')
creature.speak()