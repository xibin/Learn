
# 创建(打开)文件流

f = open('test.txt', mode='r', encoding='utf-8')
# print(f.read())
# print(f.read(10))

# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())

# print(f.readlines())

# f.close()
#
# wf = open('test2.txt', mode='w+', encoding='utf-8')
#
# for i in range(10):
#     print(f'当前的指针位置：{wf.tell()}')
#     wf.write("hello\n")
#
# wf.close()

# 指针的移动操作
# 需求：在第一个hello的后面添加一个:world
# wf = open('test2.txt', mode='r+', encoding='utf-8') #在指定位置写入数据，会造成覆盖
# # 把指针移动到第一个hello的后面
# wf.seek(5,0)
# # 把第一个hello后面的内容先读取出来
# after = wf.read() #读完之后，指针又到了文件的末尾
# # 把指针移动到第一个hello的后面
# wf.seek(5,0)
# wf.write(' world' + after)
# wf.close()

# with语句来操作文件流

with open('test3.txt',mode='w+',encoding='utf-8') as f:
    for i in range(10):
        f.write('hello python!\n')