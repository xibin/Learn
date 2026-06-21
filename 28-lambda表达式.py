#适用匿名函数计算两个数字的和


print(lambda x , y : x + y)
fn = lambda x , y : x + y


print(fn(4, 5))

# 对复杂变量进行排序
lst = [
    {'name': 'John', 'age': 80},
    {'name': 'ShiyBin', 'age': 46},
    {'name': 'Leo', 'age': 22},
]
# 根据年龄来排序
lst.sort(key = lambda item: item['age'])
print(lst)
lst.sort(key = lambda item: item['age'], reverse = True)


print(lst)