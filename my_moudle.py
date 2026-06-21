__all__ = ['my_sum']

def test(n: int) -> int:
    """
    计算一个数的阶乘
    :param n:需要计算的数
    :return:返回数的阶乘
    """
    if n == 1:
        return 1  # 递归函数退出的出口
    return n * test(n - 1)


def my_sum(n: int) -> int:
    """
    计算一个数的累加
    :param n:
    :return:
    """
    value = 0
    for i in range(n):
        value += i
    return value


if __name__ == '__main__':
    print(my_sum(10))
    print(test(10))
