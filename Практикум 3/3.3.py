import math

while True:
    n = int(input())
    if math.isqrt(n) ** 2 == n:
        print("Полный квадрат")
        break
    print("Не полный квадрат")
