class Person:

    species = '人类'

    def __init__(self, name):
        self.name = name

p1 = Person('张三')
p2 = Person('李四')

print(p1.name)
print(p2.name)

print(p1.species)
print(Person.species)

p1.name = 'zhangsan'
print(p1.name)
# 修改类属性只有一种方法
Person.species = '人科'
print(Person.species)