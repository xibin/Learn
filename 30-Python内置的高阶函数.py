# map函数
from functools import *

print(list(map(lambda n: n ** 2, [1, 2, 3, 4, 5, 6])))

# reduce函数
print(reduce(lambda x, y: x + y, [2, 4, 6, 8, 10]))
print(reduce(lambda x, y: x + y, [2, 4, 6, 8, 10], 10))

# 案例：给你一个很长的字符串，统计字符串每个单词出现的次数
str1 = "hello world python hello python java hello python flask"


# 第一步：把单词切开
# lst = str1.split(' ')
# print(lst)
# 第二步：每个单词只要出现了，那么就代表有一次
# ['hello':1,'world':1]
# new_lst = list(map(lambda item: {item: 1},lst))
# 第三步：调用reduce实现相同单词的叠加
def func(dict1, dict2):
    # 把dict1作为叠加的返回字典
    key = list(dict2.items())[0][0]  # 得到dict2中的key（单词，world）
    value = list(dict2.items())[0][1]  # 得到dict2中的value（1）
    dict1[key] = dict1.get(key, 0) + value
    return dict1


print(reduce(func, map(lambda item: {item: 1}, str1.split(' '))))

# filter函数

lst1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(filter(lambda n: n % 2 == 0, lst1)))

#sorted函数

lst23 = [
    {'name': 'John', 'age': 80},
    {'name': 'ShiyBin', 'age': 46},
    {'name': 'Leo', 'age': 22},
]
print(sorted(lst23,key=lambda age: age['age']))
print(sorted(lst23,key=lambda age: age['age'],reverse=True))

str_lst = ['hello', 'world', 'Python', 'Java']
print(sorted(str_lst, key=str.lower))