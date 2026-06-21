class Person:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f'{self.name}正在吃饭')

    @classmethod
    def work(cls):
        print('每个人都要工作')

    @staticmethod
    def run():
        print('每个人都可以跑起来')


p1 = Person('zhangsan')
p1.eat()

p1.work()
Person.work()

p1.run()
Person.run()
