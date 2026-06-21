# 创建字典
dict2 = {}
dict1 = {'name':'xibin', 'age':46}
dict3 = dict([('name','zs'),('age',41)])
dict4 = dict(name='ls', age=53, city='beijing')
print(dict1)
print(dict2)
print(dict3)
print(dict4)
dict1['address'] = 'chengdu'
print(dict1)
dict1['age'] = 55
print(dict1)
# dict1.clear()
# print(dict1)
# dict1.pop('age')
# print(dict1)
del dict1['age']
print(dict1)

# 查询
if 'address' in dict1:
    print(dict1['address'])

new_dict = dict1.fromkeys(['name','age'])
new_dict['name'] = '王五'
print(new_dict)
print(dict1['address'])
print(dict1.get('address'))

# 字典的遍历
for key, value in dict1.items():
    print(f'key={key}, value={value}')

for k in dict1.keys():
    print(k)
for v in dict1.values():
    print(v)