def my_abs(num):
    """
    该函数返回一个数字的绝对值
    :param num: 传入的数字，必须是数字，而且必传
    :return:返回该数字的绝对值
    """
    if num <= 0:
        return -num
    else:
        return num
# 在python3.5之后可以对函数的类型进行声明
print(my_abs(-100))

def new_abs(num: int) -> int:
    """
    该函数返回一个数字的绝对值
    :param num: 传入的数字，必须是数字，而且必传
    :return:返回该数字的绝对值
    """
    if num <= 0:
        return -num
    else:
        return num

print(new_abs(-88))