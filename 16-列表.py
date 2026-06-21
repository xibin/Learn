
lst = [12, 'ab', 12, 3.14, [1, 2]]

print(lst.index(12))
print(lst.count(12))
print(len(lst))

# 添加数据的操作
lst.append('hello')
lst.extend('world')
lst.insert(0, 100)
lst.insert(4,'world')
print(lst)
# 删除
# print(lst.pop(2))
# lst.pop()
# del lst[2]
# lst.remove('ab')
# 对字符串的逆序
# print(lst[::-1])
# lst.reverse()
lst2 = [4, 9, 98, 32, 2, 12]
# lst2.sort()
lst2.sort(reverse=True)
print(lst2)
print(lst)

for i in lst:
    print(i)