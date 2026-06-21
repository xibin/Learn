# age = int(input("请输入你的年龄："))
#
# if 0 < age < 18:
#     print(f"你的年龄是:{age}, 未成年")
# elif 18 <= age < 60:
#     print(f"你的年龄是：{age}，打工仔")
# else:



# 三目运算
num = int(input("请输入一个整数："))
result = f"当前的数字{num}是偶数" if num % 2 == 0 else f"当前数字{num}是奇数"
print(result)