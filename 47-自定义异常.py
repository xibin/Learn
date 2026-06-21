
class PassWordToShortError(Exception):
    """
    自定义异常，密码太短了
    """
    def __init__(self, length, min_length):
        self.length = length
        self.min_length = min_length

    #打印异常对象，就会打印str函数的返回值
    def __str__(self):
        return f'您输入的密码长度是{self.length},密码不能少于{self.min_length}个字符。'


def input_password():
    pwd = input('请输入您的密码')
    if len(pwd) < 6:
        raise PassWordToShortError(len(pwd), 6)

if __name__ == '__main__':
    try:
        input_password()
    except Exception as err:
        print(err)