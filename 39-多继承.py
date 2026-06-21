class Parent(object):

    def __init__(self, name ,*args, **kwargs):
        self.name = name
        print('Parent的init函数执行了')

    def test(self):
        print('Parent的test函数执行了')

class Son1(Parent):

    def __init__(self, name ,age, *args, **kwargs):
        self.age = age
        super().__init__(name ,*args, **kwargs)
        print('Son1的init函数被执行了')

    def test(self):
        print('Son1的test函数执行了')

class Son2(Parent):

    def __init__(self, name ,sex, *args, **kwargs):
        self.sex = sex
        super().__init__(name ,*args, **kwargs)
        print('Son2的init函数被执行了')

    def test(self):
        print('Son2的test函数执行了')

class GrandSon(Son1,Son2):

    def __init__(self, name, age, sex, *args, **kwargs):
        super().__init__(name, age, sex)
        print('GrandSon的init函数被执行了')

print(f'MRO顺序是：{GrandSon.__mro__}')
gs = GrandSon('zhangsan', 34 ,'男')
gs.test()