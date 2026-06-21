class Animal(object):

    __name = '动物'

    def __init__(self, color):
        self.__color = color

    def __run(self):
        print('动物跑起来')

    def say(self):
        self.__run()
        print(self.__color)
        print(self.__name)
        print('动物叫起来')

    def set_color(self,color):
        self.__color = color

class Dog(Animal):
    pass

d = Dog('黄色')
d.set_color('red')
d.say()
# d.__name
# Animal.__name