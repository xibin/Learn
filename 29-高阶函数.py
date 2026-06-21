# 对任意两个数字，整理之后再求和

def sum_num(a, b):
    return abs(a) + abs(b)

print(sum_num(2, -6))
#高阶函数的实现
def sum_num2(a, b, f):
    """

    :param a:
    :param b:
    :param f:对两个数字进行整理的函数
    :return:
    """
    return f(a) + f(b)

# 通过绝对值整理后再求和
print(sum_num2(4, -6, abs))
# 通过平方整理后再求和
print(sum_num2(4, -6, lambda n: n ** 2))

#第二种高阶函数
def test3(*args):
    def sum_nums():
        sum = 0
        for n in args:
            sum += n
        return sum
    return sum_nums

print(test3(1,2,3,4))
print(test3(1,2,3,4)())