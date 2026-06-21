s1 = 'hello world'
print(id(s1))
s1 = 'ababababbd'
print(id(s1))
print("-" * 100)
lst = [100, 200, 400]
print(id(lst))

lst.append(500)
lst.pop(1)
print(id(lst))
