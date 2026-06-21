my_name = "席斌"
my_age = 46
my_city ="chengdu"

print("我的名字叫：%s 我的年龄是：%d 我所在的城市：%s" % (my_name, my_age, my_city))

# 特殊的格式
money = 8768
num = 1.71
print("我的金额是：%5d" % money)
print("我的金额是：%d" % money)

# 精确到小数点后一位
print("%.1f" % num)

num01 = 22.345
print("%.2f" % num01)
from decimal import Decimal
Decimal("22.345")
print(Decimal(str(num01)).quantize(Decimal("0.00"), rounding='ROUND_HALF_UP'))

# 第二种格式化
print(f"我的名字叫：{my_name} 我的年龄是：{my_age} 我所在的城市：{my_city}")

num_squer = 2 ** 0.5
print(num_squer)
