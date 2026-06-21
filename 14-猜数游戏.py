import random
print("-" * 50)
print("欢迎来到猜数字游戏")
print("规则一：系统后每次自动产生一个1-10的随机数")
print("规则二：每次游戏最多只能猜三次")
print("规则三：进入游戏或者继续玩，输入: yes或者y")
print("规则四：离开游戏，输入no或者n")
print("-" * 50)
n = 0
while True:
    order = input("请输入是否开始游戏：")
    if order  == 'yes' or order == 'y':
        number = random.randint(1, 10)
        n += 1
        for i in range(1,4):
            my_num = int(input("请玩家输入所猜的数字:"))
            if my_num == number:
                print(f"恭喜你，猜中了，答案就是{my_num}")
            elif my_num > number:
                print(f"你猜的数字太大了，还剩下{3-i}")
            else:
                print(f"你猜的数字太小了，还剩下{3-i}")
        else:
            print(f"你上次都是猜错了，正确的答案是{number}")
        pass
    elif order == 'no' or order == 'n':
        print("谢谢，GAME OVER!")
        break
    else:
        print("请出入正确的指令!")
