def test1():
    print('hello, world')
    return
    print('laoxiao')

result = test1()
print(result)

def test2(x, y):
    x2 = x ** 2
    y2 = y ** 2
    # return x2, y2
    return [ x2, y2 ]

result = test2(2, 3)
r1, r2 = test2(2, 3)
print(result, type(result))
print(r1, r2)