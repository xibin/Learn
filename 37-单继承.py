class Animal(object):
    name = 'Animal'

    def say(self):
        print('动物的叫声')

class Dog(Animal):

    def see_home(self):
        print('狗可以看家')

d = Dog()
d.say()
print(d.name)
d.see_home()

print(type(d))

print(isinstance(d, Dog))
print(isinstance(d, Animal))

print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))
print(issubclass(Dog, object))