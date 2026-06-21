import traceback
try:
    f = open('abc.txt','r')
    s = f.readline()
    num = int(s.strip())
except FileNotFoundError:
    print(traceback.format_exc())
    print('文件不存在')
except ValueError:
    print(traceback.format_exc())
except Exception:
    print(traceback.format_exc())
else:
    print('没有异常，很高兴')
finally:
    if f:
        print('不管有没异常都会执行的代码')
        f.close()

print('程序完成')