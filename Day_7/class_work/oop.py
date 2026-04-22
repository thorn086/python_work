# class Bird:
#     def __init__(self, color):
#         self.color = color

class Animal:

    def __init__(self, age, color):
        self.age = age
        self.color = color

    def born(self):
        print("This animal has been born")

    def talk(self):
        print('This animal can talk')

class Bird(Animal):
    pass

tweetie = Bird(4, "yellow")

tweetie.born()
