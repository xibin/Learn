a = 20

def test1():
    b = 100
    print(a)
    return b ** (1/2), a ** 2

print(test1())


def test2():
    global a #在函数内部，适用globe声明a为全局变量
    a = 30 #对全局变量赋值
    print(a)

test2()
print(a)