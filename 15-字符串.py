s='abcdefhijk'
print(s[2:6:1])
print(s[2:6])
print(s[-8:-4])
print(s[:4])
print(s[5:])

# 字符串的倒序
print(s[::-1])


#字符串的函数
ss='hellopythonworld'
# 除了查找目标字符串之外，还可以做判断
print(ss.find('py'))
print(ss.find('hi'))
# print(ss.index('hi'))
#字符串切割
sss = 'I am  a student'
print(sss.split(' ')) #分隔符不会在结果中出现

print(sss.partition(' ')) #区分：分隔符单独一个区

# 字符串替换

print(sss.replace('student', 'worker'))