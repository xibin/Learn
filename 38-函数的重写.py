class Parent:

    def __init__(self, name):
        self.name = name
        print('Parent 的init函数被执行了')

    def say_hello(self):
        print(f'{self.name}: hello')
        print('Parent的say_hello函数被执行了')


class Son(Parent):

    def __init__(self, name , age):
        super().__init__(name)
        self.age = age
        print('Son的init函数被执行')
    def say_hello(self):
        print(f'{self.name}: say hello world')
        print('Son的say_hello函数被执行了')

s1 = Son('张三',18)
s1.say_hello()