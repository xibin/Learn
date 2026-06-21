# 形式参数
def test1(x,y):
    return x+y

result = test1(10,20)
print(result)
print(test1(y=10,x=20))

# 默认值参数
def test2(x, y, init_sum=100):
    init_sum += x + y
    return init_sum
print(test2(10,20,))
print(test2(10,20,200))

def test3(*args, init_sum=100):
    print(type(args))
    if args:
        # for i in args:
        #     init_sum += i
        return init_sum + sum(args)
    return init_sum
print(test3())
print(test3(10,20,50,init_sum=60))
print(test3(10,20,30,40,init_sum=200))

def test4(init_sum=100, **kwargs):
    print(type(kwargs))
    for k, v in kwargs.items():
        print(f'参数的名字:{k}，参数的值:{v}')
    return init_sum + sum(kwargs.values())

print(test4(x=10, y=20, init_sum=100))