# 1.计算 1～100的所有奇数和
from audioop import mul

my_sum = 0
for n in range(1, 100, 2):
    my_sum += n
print(f"结果是: {my_sum}")

my_sum = 0
for n in range(100):
    if n % 2 != 0:
        my_sum += n
print(f"结果是: {my_sum}")

n = 0
my_sum = 0
while True:
    n += 1
    if n > 100:
        break
    if n % 2 != 0:
        my_sum += n
print(f"结果是: {my_sum}")

my_sum = 0
for n in range(100):
    if n % 2 == 0:
        continue
    my_sum += n
print(f"结果是: {my_sum}")

for i in range(1, 10):
    for j in range(1, i):
        print(f"{j} x {i} = {j * i}", end="\t")
    print()

i = 1
while i <= 9:
    j = 1
    while True:
        if j >= i:
            break
        print(f"{j} x {i} = {j * i}", end="\t")
        j += 1
    i += 1
    print()
