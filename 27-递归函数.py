# 需求：计算一个正整数的阶乘

def test(n: int) -> int:
    """
    计算一个数的阶乘
    :param n:需要计算的数
    :return:返回数的阶乘
    """
    if n == 1:
        return 1 #递归函数退出的出口
    return n * test(n - 1)

print(test(6))