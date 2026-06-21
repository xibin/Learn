# 1.数学运算符

s1 = 'abc' + 'efg'
lst = [100]
lst2 = lst + [1, 3.14, 'abc']
print(lst2)
lst += [1, 3.14, 'abc']
print(lst)

print('-' * 50)
print([1, 2] * 50)
lst *= 50
print(lst)

lst1 = ['abc', 1, 2]
lst2 = ['abc', 2, 3]
print(lst1 < lst2)

t1=(100,200)
print(100 in t1)
print(10 not in t1)

# 内置函数
print(max(t1))
print(min(t1))
print(sum(t1))

print(max("hello"))